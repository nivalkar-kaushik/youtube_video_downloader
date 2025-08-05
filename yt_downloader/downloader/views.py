import json
import os

from django.conf import settings
from django.http import FileResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .services import download_video, get_video_info


def home(request):
    return render(request, "downloader/index.html")


@csrf_exempt
def fetch_info(request):
    if request.method == "POST":
        data = json.loads(request.body)
        url = data.get("url")
        try:
            info = get_video_info(url)
            return JsonResponse({"status": "success", "data": info})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)


@csrf_exempt
def download(request):
    if request.method == "POST":
        data = json.loads(request.body)
        url = data.get("url")
        format_id = data.get("format_id")
        try:
            filepath = download_video(url, format_id)
            return FileResponse(open(filepath, "rb"), as_attachment=True)
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)}, status=400)
