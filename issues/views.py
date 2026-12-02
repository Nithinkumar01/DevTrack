from django.shortcuts import render

# Create your views here.
import json
from pathlib import Path
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from issues.models import CriticalIssue, Issue, LowPriorityIssue, Reporter


def _data_path(filename):
    base = Path(settings.BASE_DIR)
    return base / filename


def _load_json(filename):
    path = _data_path(filename)
    if not path.exists():
        path.write_text("[]", encoding="utf-8")
        return []
    content = path.read_text(encoding="utf-8").strip()
    if not content:
        return []
    return json.loads(content)


def _save_json(filename, data):
    path = _data_path(filename)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def _build_issue(payload):
    priority = payload.get("priority")
    kwargs = {
        "id": payload.get("id"),
        "title": payload.get("title"),
        "description": payload.get("description"),
        "status": payload.get("status"),
        "priority": priority,
        "reporter_id": payload.get("reporter_id"),
        "created_at": payload.get("created_at"),
    }
    if priority == "critical":
        return CriticalIssue(**kwargs)
    if priority == "low":
        return LowPriorityIssue(**kwargs)
    return Issue(**kwargs)


@csrf_exempt
def reporters_view(request):
    if request.method == "GET":
        reporters = _load_json("reporters.json")
        raw_id = request.GET.get("id")
        if raw_id is not None:
            try:
                reporter_id = int(raw_id)
            except ValueError:
                return JsonResponse({"error": "Invalid id parameter"}, status=400)
            for reporter in reporters:
                if reporter.get("id") == reporter_id:
                    return JsonResponse(reporter, status=200)
            return JsonResponse({"error": "Reporter not found"}, status=404)
        return JsonResponse(reporters, safe=False, status=200)

    if request.method == "POST":
        try:
            payload = json.loads(request.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return JsonResponse({"error": "Invalid JSON payload"}, status=400)

        reporter = Reporter(
            id=payload.get("id"),
            name=payload.get("name"),
            email=payload.get("email"),
            team=payload.get("team"),
        )
        try:
            reporter.validate()
        except ValueError as exc:
            return JsonResponse({"error": str(exc)}, status=400)

        reporters = _load_json("reporters.json")
        if any(r.get("id") == reporter.id for r in reporters):
            return JsonResponse({"error": "Reporter with this id already exists"}, status=400)

        record = reporter.to_dict()
        reporters.append(record)
        _save_json("reporters.json", reporters)
        return JsonResponse(record, status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)


@csrf_exempt
def issues_view(request):
    if request.method == "GET":
        issues = _load_json("issues.json")
        raw_id = request.GET.get("id")
        status_filter = request.GET.get("status")

        if raw_id is not None:
            try:
                issue_id = int(raw_id)
            except ValueError:
                return JsonResponse({"error": "Invalid id parameter"}, status=400)
            for issue in issues:
                if issue.get("id") == issue_id:
                    return JsonResponse(issue, status=200)
            return JsonResponse({"error": "Issue not found"}, status=404)

        if status_filter is not None:
            filtered = [i for i in issues if i.get("status") == status_filter]
            return JsonResponse(filtered, safe=False, status=200)

        return JsonResponse(issues, safe=False, status=200)

    if request.method == "POST":
        try:
            payload = json.loads(request.body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return JsonResponse({"error": "Invalid JSON payload"}, status=400)

        issue = _build_issue(payload)
        try:
            issue.validate()
        except ValueError as exc:
            return JsonResponse({"error": str(exc)}, status=400)

        reporters = _load_json("reporters.json")
        if not any(r.get("id") == issue.reporter_id for r in reporters):
            return JsonResponse({"error": "Reporter not found"}, status=404)

        issues = _load_json("issues.json")
        if any(i.get("id") == issue.id for i in issues):
            return JsonResponse({"error": "Issue with this id already exists"}, status=400)

        response_data = issue.to_dict()
        issues.append(response_data)
        _save_json("issues.json", issues)

        response_with_msg = dict(response_data)
        response_with_msg["message"] = issue.describe()
        return JsonResponse(response_with_msg, status=201)

    return JsonResponse({"error": "Method not allowed"}, status=405)