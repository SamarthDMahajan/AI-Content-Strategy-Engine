from fastapi import APIRouter, Depends, HTTPException, Query, status
from typing import List, Optional, Dict, Any
from datetime import datetime
import json

# Create router
router = APIRouter()

# Mock data for trends
MOCK_TRENDS = [
    {
        "id": 1,
        "topic": "Acne patch routines",
        "platform": "YouTube",
        "growth": "+45%",
        "sentiment": "Positive",
        "volume": "High",
        "category": "Skincare",
        "related_keywords": ["pimple patches", "overnight acne treatment", "hydrocolloid patches"],
        "created_at": "2025-08-10T12:00:00Z"
    },
    {
        "id": 2,
        "topic": "Glass skin tips",
        "platform": "Reddit",
        "growth": "+32%",
        "sentiment": "Positive",
        "volume": "Medium",
        "category": "Skincare",
        "related_keywords": ["korean skincare", "dewy skin", "skin hydration"],
        "created_at": "2025-08-09T14:30:00Z"
    },
    {
        "id": 3,
        "topic": "Sustainable packaging",
        "platform": "Twitter",
        "growth": "+28%",
        "sentiment": "Positive",
        "volume": "Medium",
        "category": "Sustainability",
        "related_keywords": ["eco-friendly", "plastic-free", "biodegradable"],
        "created_at": "2025-08-08T09:15:00Z"
    },
    {
        "id": 4,
        "topic": "Skincare minimalism",
        "platform": "Google Trends",
        "growth": "+21%",
        "sentiment": "Neutral",
        "volume": "Low",
        "category": "Skincare",
        "related_keywords": ["simple routine", "essential products", "less is more"],
        "created_at": "2025-08-07T16:45:00Z"
    },
    {
        "id": 5,
        "topic": "UGC skincare reviews",
        "platform": "YouTube",
        "growth": "+38%",
        "sentiment": "Mixed",
        "volume": "High",
        "category": "Reviews",
        "related_keywords": ["honest reviews", "user generated content", "before and after"],
        "created_at": "2025-08-06T11:20:00Z"
    },
    {
        "id": 6,
        "topic": "Skin barrier repair",
        "platform": "Reddit",
        "growth": "+41%",
        "sentiment": "Positive",
        "volume": "High",
        "category": "Skincare",
        "related_keywords": ["damaged skin", "ceramides", "gentle skincare"],
        "created_at": "2025-08-05T13:10:00Z"
    }
]

@router.get("/", response_model=List[Dict[str, Any]])
async def get_trends(
    platform: Optional[str] = None,
    category: Optional[str] = None,
    sentiment: Optional[str] = None,
    volume: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get trending topics across platforms with optional filtering
    """
    filtered_trends = MOCK_TRENDS

    # Apply filters
    if platform:
        filtered_trends = [t for t in filtered_trends if t["platform"].lower() == platform.lower()]
    
    if category:
        filtered_trends = [t for t in filtered_trends if t["category"].lower() == category.lower()]
    
    if sentiment:
        filtered_trends = [t for t in filtered_trends if t["sentiment"].lower() == sentiment.lower()]
    
    if volume:
        filtered_trends = [t for t in filtered_trends if t["volume"].lower() == volume.lower()]
    
    # Apply limit
    filtered_trends = filtered_trends[:limit]
    
    return filtered_trends

@router.get("/{trend_id}", response_model=Dict[str, Any])
async def get_trend(trend_id: int):
    """
    Get a specific trend by ID
    """
    for trend in MOCK_TRENDS:
        if trend["id"] == trend_id:
            return trend
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Trend with ID {trend_id} not found"
    )

@router.get("/platforms", response_model=List[str])
async def get_platforms():
    """
    Get list of available platforms
    """
    platforms = list(set(trend["platform"] for trend in MOCK_TRENDS))
    return platforms

@router.get("/categories", response_model=List[str])
async def get_categories():
    """
    Get list of available categories
    """
    categories = list(set(trend["category"] for trend in MOCK_TRENDS))
    return categories

@router.get("/analyze/{trend_id}", response_model=Dict[str, Any])
async def analyze_trend(trend_id: int):
    """
    Get detailed analysis for a specific trend
    """
    for trend in MOCK_TRENDS:
        if trend["id"] == trend_id:
            # Add additional analysis data
            analysis = {
                **trend,
                "audience_demographics": {
                    "age_groups": ["18-24", "25-34"],
                    "primary_gender": "Female",
                    "interests": ["Beauty", "Wellness", "Sustainability"]
                },
                "content_formats": [
                    {"format": "Video", "engagement_rate": "8.2%"},
                    {"format": "Image", "engagement_rate": "6.5%"},
                    {"format": "Text", "engagement_rate": "3.1%"}
                ],
                "best_posting_times": [
                    {"day": "Monday", "time": "7:00 PM - 9:00 PM"},
                    {"day": "Wednesday", "time": "12:00 PM - 2:00 PM"},
                    {"day": "Saturday", "time": "10:00 AM - 12:00 PM"}
                ],
                "similar_trends": [
                    {"id": t["id"], "topic": t["topic"]} 
                    for t in MOCK_TRENDS 
                    if t["category"] == trend["category"] and t["id"] != trend["id"]
                ][:3]
            }
            return analysis
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Trend with ID {trend_id} not found"
    )
