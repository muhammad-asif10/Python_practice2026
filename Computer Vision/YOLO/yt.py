import yt_dlp

def download_video_yt_dlp(url, resolution):
    # Format options for yt-dlp
    # 'bestvideo[height<=HEIGHT]+bestaudio/best' selects the best video up to the specified height and merges with best audio.
    format_selector = f'bestvideo[height<={resolution[:-1]}][ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best'

    ydl_opts = {
        'format': format_selector,
        'outtmpl': '%(title)s.%(ext)s', # Output file template
        'merge_output_format': 'mp4',  # Ensure output is mp4
        'noplaylist': True,            # Only download the single video URL provided
        'progress_hooks': [lambda d: print(f"Downloading: {d['filename']} - {d['_percent_str']} status: {d['status']}") if d['status'] != 'finished' else print("Download complete!")],
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except Exception as e:
        print(f"An error occurred: {e}")

# Example usage
video_url = "https://youtu.be/Snyg0RqpVxY?si=7AhI8tco_knU4Ek5"
desired_resolution_height = "720p" # Use height value, e.g., "1080p" or "4k" (needs FFmpeg)

download_video_yt_dlp(video_url, desired_resolution_height)
