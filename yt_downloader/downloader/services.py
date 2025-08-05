import yt_dlp


def get_video_info(url):
    ydl_opts = {"quiet": True, "skip_download": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        formats = [
            {
                "format_id": f["format_id"],
                "ext": f["ext"],
                "resolution": f.get("resolution", f.get("format_note", "audio")),
                "filesize": f.get("filesize"),
            }
            for f in info.get("formats", [])
            if f.get("filesize")
        ]
    return {
        "title": info.get("title"),
        "thumbnail": info.get("thumbnail"),
        "formats": formats,
    }


def download_video(url, format_id, output_path="downloads/"):
    ydl_opts = {"format": format_id, "outtmpl": f"{output_path}%(title)s.%(ext)s"}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
    return filename
