import json
import pytest


@pytest.mark.anyio
async def test_onboarding_state_persistence_and_role_isolation(client, teacher_auth, student_auth):
    # 1. Initial GET for teacher should return null/empty onboarding_state
    t_get = await client.get("/api/v1/preferences", headers=teacher_auth)
    assert t_get.status_code == 200
    assert t_get.json().get("onboarding_state") is None

    # 2. Save teacher onboarding progress
    teacher_payload = {
        "teacher_tour_v1": {
            "userId": "teacher-1",
            "role": "teacher",
            "tourId": "teacher_tour_v1",
            "currentStepIndex": 2,
            "currentStepId": "teacher-create-wizard",
            "completedSteps": ["teacher-dashboard", "teacher-create-assessment"],
            "skippedSteps": [],
            "status": "IN_PROGRESS",
            "mode": "interactive",
            "existingUserInvited": True,
            "lastUpdatedAt": "2026-12-02T06:00:00.000Z",
            "completedAt": None,
        }
    }
    t_put = await client.put(
        "/api/v1/preferences",
        json={"onboarding_state": json.dumps(teacher_payload)},
        headers=teacher_auth,
    )
    assert t_put.status_code == 200
    saved_t = json.loads(t_put.json()["onboarding_state"])
    assert saved_t["teacher_tour_v1"]["status"] == "IN_PROGRESS"
    assert saved_t["teacher_tour_v1"]["currentStepIndex"] == 2
    assert saved_t["teacher_tour_v1"]["mode"] == "interactive"

    # 3. Student account MUST remain completely isolated from Teacher's onboarding state
    s_get = await client.get("/api/v1/preferences", headers=student_auth)
    assert s_get.status_code == 200
    assert s_get.json().get("onboarding_state") is None

    # 4. Save student COMPLETED onboarding state
    student_payload = {
        "student_tour_v1": {
            "userId": "student-1",
            "role": "student",
            "tourId": "student_tour_v1",
            "currentStepIndex": 10,
            "currentStepId": "student-help-settings",
            "completedSteps": ["student-dashboard", "student-available-exams"],
            "skippedSteps": [],
            "status": "COMPLETED",
            "mode": "explanation",
            "existingUserInvited": True,
            "lastUpdatedAt": "2026-12-02T06:05:00.000Z",
            "completedAt": "2026-12-02T06:05:00.000Z",
        }
    }
    s_put = await client.put(
        "/api/v1/preferences",
        json={"onboarding_state": json.dumps(student_payload)},
        headers=student_auth,
    )
    assert s_put.status_code == 200

    # 5. Re-verify teacher onboarding state was untouched by student update
    t_get_again = await client.get("/api/v1/preferences", headers=teacher_auth)
    assert t_get_again.status_code == 200
    reloaded_t = json.loads(t_get_again.json()["onboarding_state"])
    assert reloaded_t["teacher_tour_v1"]["status"] == "IN_PROGRESS"
    assert "student_tour_v1" not in reloaded_t

    # 6. Resetting visual preferences must NOT clear persisted onboarding_state across devices
    s_reset = await client.post("/api/v1/preferences/reset", headers=student_auth)
    assert s_reset.status_code == 200
    s_after_reset = await client.get("/api/v1/preferences", headers=student_auth)
    assert s_after_reset.status_code == 200
    reloaded_s = json.loads(s_after_reset.json()["onboarding_state"])
    assert reloaded_s["student_tour_v1"]["status"] == "COMPLETED"


@pytest.mark.anyio
async def test_auth_is_new_user_flag_for_register_login_and_google(client):
    # 1. Standard email registration returns is_new_user=True
    reg_res = await client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Onboarding New Teacher",
            "email": "new.teacher.onboard@example.com",
            "password": "StrongPassword123!",
            "role": "teacher",
        },
    )
    assert reg_res.status_code == 200
    assert reg_res.json().get("is_new_user") is True

    # 2. Subsequent login with same user returns is_new_user=False
    login_res = await client.post(
        "/api/v1/auth/login",
        json={
            "email": "new.teacher.onboard@example.com",
            "password": "StrongPassword123!",
            "role": "teacher",
        },
    )
    assert login_res.status_code == 200
    assert login_res.json().get("is_new_user") is False

    # 3. First Google signup returns is_new_user=True
    g1_res = await client.post(
        "/api/v1/auth/google",
        json={
            "email": "google.new.user@example.com",
            "name": "Google New User",
            "google_id": "g-sub-onboard-1",
            "role": "student",
        },
    )
    assert g1_res.status_code == 200
    assert g1_res.json().get("is_new_user") is True

    # 4. Subsequent Google login for existing user returns is_new_user=False
    g2_res = await client.post(
        "/api/v1/auth/google",
        json={
            "email": "google.new.user@example.com",
            "name": "Google New User",
            "google_id": "g-sub-onboard-1",
            "role": "student",
        },
    )
    assert g2_res.status_code == 200
    assert g2_res.json().get("is_new_user") is False
