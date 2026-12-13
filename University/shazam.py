import numpy as np
from scipy.ndimage import maximum_filter
from scipy.signal import stft


def extract_peaks(
    samples: np.ndarray,
    fs: int = 11025,
    neighborhood: tuple[int, int] = (5, 5),
    amp_percentile: float = 80.0,
):
    """Return (time_idx, freq_idx) coordinates of prominent local spectrogram maxima."""
    _, _, zxx = stft(samples, fs=fs, nperseg=1024, noverlap=512)
    mag = np.abs(zxx)
    log_mag = np.log1p(mag)

    local_max = log_mag == maximum_filter(log_mag, size=neighborhood)
    threshold = np.percentile(log_mag, amp_percentile)
    freq_idx, time_idx = np.where(local_max & (log_mag >= threshold))

    order = np.argsort(time_idx)
    return time_idx[order], freq_idx[order]


def generate_hashes(
    time_idx: np.ndarray,
    freq_idx: np.ndarray,
    fan_out: int = 4,
    dt_min: int = 1,
    dt_max: int = 20,
    freq_bin_group: int = 1,
):
    """
    Create hashes: (f1_q, f2_q, dt) -> anchor_time_idx
    """
    hashes = []
    n_peaks = len(time_idx)

    for i in range(n_peaks):
        t1 = int(time_idx[i])
        f1 = int(freq_idx[i]) // freq_bin_group
        paired = 0
        for j in range(i + 1, n_peaks):
            t2 = int(time_idx[j])
            f2 = int(freq_idx[j]) // freq_bin_group
            dt = t2 - t1
            if dt < dt_min:
                continue
            if dt > dt_max:
                break
            hashes.append(((f1, f2, dt), t1))
            paired += 1
            if paired >= fan_out:
                break
    return hashes


def make_song(freqs_hz: list[float], duration_s: float = 8.0, fs: int = 11025) -> np.ndarray:
    """Create a melody signal with harmonics and subtle pitch glides."""
    t = np.linspace(0, duration_s, int(fs * duration_s), endpoint=False)
    signal = np.zeros_like(t)
    segment_len = len(t) // len(freqs_hz)

    for idx, base_f in enumerate(freqs_hz):
        start = idx * segment_len
        end = len(t) if idx == len(freqs_hz) - 1 else (idx + 1) * segment_len
        seg_len = end - start
        seg_t = np.arange(seg_len) / fs
        inst_f = np.linspace(base_f, base_f * 1.04, seg_len)
        phase = 2 * np.pi * np.cumsum(inst_f) / fs

        tone = (
            1.0 * np.sin(phase)
            + 0.45 * np.sin(2 * phase)
            + 0.20 * np.sin(3 * phase)
        )
        fade_len = min(80, seg_len // 10)
        if fade_len > 1:
            env = np.ones(seg_len)
            env[:fade_len] = np.linspace(0, 1, fade_len)
            env[-fade_len:] = np.linspace(1, 0, fade_len)
            tone *= env

        signal[start:end] = tone
    return signal


def match_clip(
    query_samples: np.ndarray,
    db_index: dict[str, dict[tuple[int, int, int], list[int]]],
    fs: int = 11025,
    hop_size: int = 512,
    offset_bucket_size: int = 2,
):
    """Return sorted list of (song_name, best_score, best_offset_seconds)."""
    q_t, q_f = extract_peaks(query_samples, fs=fs)
    q_hashes = generate_hashes(q_t, q_f)

    results = []
    for song_name, song_map in db_index.items():
        offset_counts: dict[int, int] = {}
        for h, t_query in q_hashes:
            if h in song_map:
                for t_db in song_map[h]:
                    bucket = (t_db - t_query) // offset_bucket_size
                    offset_counts[bucket] = offset_counts.get(bucket, 0) + 1

        if offset_counts:
            best_bucket, best_score = max(offset_counts.items(), key=lambda item: item[1])
            best_offset_frames = best_bucket * offset_bucket_size
            best_offset_sec = (best_offset_frames * hop_size) / fs
        else:
            best_score = 0
            best_offset_sec = 0.0

        results.append((song_name, best_score, best_offset_sec))

    return sorted(results, key=lambda item: item[1], reverse=True)


if __name__ == "__main__":
    rng = np.random.default_rng(42)
    fs = 11025

    # Keep frequency bands well separated so tracks do not share accidental harmonic peaks
    songs = {
        "Track A - Synth Riff": make_song([520, 610, 700, 820, 940, 1080], duration_s=8.0, fs=fs),
        "Track B - Bassline": make_song([110, 125, 140, 155, 170, 185], duration_s=8.0, fs=fs),
        "Track C - Arpeggio": make_song([1450, 1650, 1850, 2100, 2350, 2600], duration_s=8.0, fs=fs),
    }

    database = {}
    for name, audio in songs.items():
        t_idx, f_idx = extract_peaks(audio, fs=fs)
        song_hashes = generate_hashes(t_idx, f_idx)
        inverted: dict[tuple[int, int, int], list[int]] = {}
        for h, t_anchor in song_hashes:
            inverted.setdefault(h, []).append(t_anchor)
        database[name] = inverted

    start_sample = int(2.0 * fs)
    end_sample = int(5.5 * fs)
    snippet = songs["Track A - Synth Riff"][start_sample:end_sample]
    noisy_snippet = snippet + rng.normal(0, 0.12, size=snippet.shape)

    results = match_clip(noisy_snippet, database, fs=fs)
    print("Match alignment scores (higher = stronger time-offset lock):")
    for song_name, score, offset_sec in results:
        print(f"  {song_name:<24}: score={score:<3} (at ~{offset_sec:.2f}s)")