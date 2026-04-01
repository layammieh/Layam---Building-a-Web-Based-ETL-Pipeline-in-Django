from django.shortcuts import render, HttpResponse
from .etl import run_etl
import os

def upload_and_run(request):
    if request.method == "POST" and request.FILES.get('csvfile'):
        file = request.FILES['csvfile']
        file_path = "students.csv"

        # Save the uploaded file locally
        with open(file_path, "wb+") as f:
            for chunk in file.chunks():
                f.write(chunk)

        run_etl(file_path) # Trigger the logic from Phase 3
        return HttpResponse("<h2>ETL Success!</h2><p>Data has been extracted, transformed, and loaded.</p>")

    return render(request, "upload.html")