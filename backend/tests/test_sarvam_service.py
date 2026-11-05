import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from app.services.sarvam_service import SarvamService


@pytest.mark.asyncio
async def test_get_call_insights_out_of_stock():
    """Verify that when blood is not available, get_call_insights returns accurate status and no fake tokens."""
    svc = SarvamService()

    fake_items = [
        {
            "job_id": "job-oos-123",
            "interaction_id": "20261030/123",
            "duration_in_seconds": 45.2,
            "language_name": "English",
            "agent_variables": {
                "patient_name": "Test Patient",
                "blood_bank_name": "City Blood Bank",
                "blood_available": "no",
                "stock_status": "Not Available",
                "call_summary": "The blood bank stated that O+ blood is unavailable due to high demand and recommended St. Johns Hospital."
            },
            "original_transcript": [
                {"role": "agent", "text": "Is O+ blood available?"},
                {"role": "user", "text": "No, it is not available currently."}
            ]
        }
    ]

    mock_res = MagicMock()
    mock_res.status_code = 200
    mock_res.json.return_value = {"items": fake_items}

    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_res
        insights = await svc.get_call_insights("job-oos-123", patient_name="Test Patient", blood_bank_name="City Blood Bank")

        assert insights["success"] is True
        assert insights["is_out_of_stock"] is True
        assert insights["status"] == "Out of Stock"
        assert insights["stock_status"] == "Blood Not Available / Out of Stock"
        assert insights["reference_number"] is None
        assert insights["duty_officer"] is None
        assert len(insights["dialogue_turns"]) == 2
        assert "St. Johns Hospital" in (insights.get("recommended_facility") or "")


@pytest.mark.asyncio
async def test_get_call_insights_reserved():
    """Verify that when blood is reserved, get_call_insights returns reservation details."""
    svc = SarvamService()

    fake_items = [
        {
            "job_id": "job-res-456",
            "interaction_id": "20261030/456",
            "duration_in_seconds": 60.0,
            "language_name": "English",
            "agent_variables": {
                "patient_name": "Jane Doe",
                "blood_bank_name": "Red Cross",
                "blood_available": "yes",
                "stock_status": "Confirmed In Stock & Reserved",
                "reservation_token": "TKN-789",
                "duty_officer_name": "Dr. Kumar",
                "call_summary": "Reserved 2 units of O+ blood for Jane Doe under token TKN-789."
            },
            "original_transcript": [
                {"role": "agent", "text": "Can you hold 2 units of O+?"},
                {"role": "user", "text": "Yes, reserved under token TKN-789."}
            ]
        }
    ]

    mock_res = MagicMock()
    mock_res.status_code = 200
    mock_res.json.return_value = {"items": fake_items}

    with patch("httpx.AsyncClient.get", new_callable=AsyncMock) as mock_get:
        mock_get.return_value = mock_res
        insights = await svc.get_call_insights("job-res-456", patient_name="Jane Doe", blood_bank_name="Red Cross")

        assert insights["success"] is True
        assert insights["is_out_of_stock"] is False
        assert insights["status"] == "Units Reserved"
        assert insights["reference_number"] == "TKN-789"
        assert insights["duty_officer"] == "Dr. Kumar"
        assert len(insights["dialogue_turns"]) == 2
