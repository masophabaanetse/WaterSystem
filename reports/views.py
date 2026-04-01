from django.shortcuts import render
import random
import json

leak_data = []

def home(request):
    return render(request, 'home.html', {
        'notifications': len(leak_data)
    })


def report_leak(request):
    if request.method == "POST":
        tracking_id = random.randint(1000, 9999)

        issue_type = request.POST.get('issue_type')
        lat = request.POST.get('latitude')
        lng = request.POST.get('longitude')

        if lat and lng:
            leak_data.append({
                "lat": float(lat),
                "lng": float(lng),
                "issue": issue_type,
                "status": "Pending",
                "tracking_id": tracking_id
            })

        return render(request, 'report_leak.html', {
            'message': f"Report submitted! Tracking ID #{tracking_id}",
            'notifications': len(leak_data)
        })

    return render(request, 'report_leak.html', {
        'notifications': len(leak_data)
    })


def track(request):
    result = None
    error = None
    message = None

    if request.method == "POST":
        tracking_id = request.POST.get('tracking_id')

        if not tracking_id or not tracking_id.isdigit():
            error = "❌ Please enter numbers only."
        else:
            for leak in leak_data:
                if str(leak.get("tracking_id")) == tracking_id:
                    result = leak
                    message = "✅ Report found successfully!"

            if not result:
                error = "❌ No report found with this reference number."

        return render(request, 'track.html', {
            'result': result,
            'tracking_id': tracking_id,
            'error': error,
            'message': message,
            'notifications': len(leak_data)
        })

    return render(request, 'track.html', {
        'notifications': len(leak_data)
    })


def dashboard(request):
    leaks_json = json.dumps(leak_data)

    return render(request, 'dashboard.html', {
        'leaks': leaks_json,
        'notifications': len(leak_data)
    })