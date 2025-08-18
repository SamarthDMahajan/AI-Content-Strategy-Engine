from fastapi import APIRouter, Depends, HTTPException, Query, status, File, UploadFile
from typing import List, Optional, Dict, Any
from datetime import datetime
import json

# Create router
router = APIRouter()

# Mock data for content analysis
MOCK_CONTENT = [
    {
        "id": 1,
        "title": "10 Days Glass Skin Challenge",
        "platform": "Instagram",
        "format": "Reels",
        "engagement": 45000,
        "impressions": 120000,
        "publish_date": "2025-07-15",
        "best_time": "7:30 PM",
        "hook_style": "Challenge",
        "content_type": "Tutorial",
        "tone_of_voice": "Enthusiastic",
        "key_triggers": ["Before/After", "Quick Results", "Step-by-Step"],
        "performance": {
            "engagement": 92,
            "reach": 88,
            "conversion": 76
        }
    },
    {
        "id": 2,
        "title": "Nighttime Skincare Routine",
        "platform": "YouTube",
        "format": "Short",
        "engagement": 32000,
        "impressions": 95000,
        "publish_date": "2025-07-10",
        "best_time": "8:45 PM",
        "hook_style": "Question",
        "content_type": "How-to",
        "tone_of_voice": "Calm",
        "key_triggers": ["Relaxing", "Self-care", "Expert Tips"],
        "performance": {
            "engagement": 85,
            "reach": 79,
            "conversion": 68
        }
    },
    {
        "id": 3,
        "title": "Acne Treatment Myths",
        "platform": "Twitter",
        "format": "Thread",
        "engagement": 28000,
        "impressions": 82000,
        "publish_date": "2025-07-05",
        "best_time": "12:15 PM",
        "hook_style": "Myth-busting",
        "content_type": "Educational",
        "tone_of_voice": "Authoritative",
        "key_triggers": ["Debunking", "Expert Opinion", "Surprising Facts"],
        "performance": {
            "engagement": 81,
            "reach": 75,
            "conversion": 62
        }
    },
    {
        "id": 4,
        "title": "Sustainable Skincare Products Review",
        "platform": "YouTube",
        "format": "Long-form",
        "engagement": 38000,
        "impressions": 110000,
        "publish_date": "2025-06-28",
        "best_time": "6:00 PM",
        "hook_style": "Review",
        "content_type": "Product Review",
        "tone_of_voice": "Honest",
        "key_triggers": ["Eco-friendly", "Honest Review", "Comparison"],
        "performance": {
            "engagement": 87,
            "reach": 82,
            "conversion": 71
        }
    }
]

@router.get("/", response_model=List[Dict[str, Any]])
async def get_content_list(
    platform: Optional[str] = None,
    format: Optional[str] = None,
    content_type: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get list of analyzed content with optional filtering
    """
    filtered_content = MOCK_CONTENT

    # Apply filters
    if platform:
        filtered_content = [c for c in filtered_content if c["platform"].lower() == platform.lower()]
    
    if format:
        filtered_content = [c for c in filtered_content if c["format"].lower() == format.lower()]
    
    if content_type:
        filtered_content = [c for c in filtered_content if c["content_type"].lower() == content_type.lower()]
    
    # Apply limit
    filtered_content = filtered_content[:limit]
    
    return filtered_content

@router.get("/{content_id}", response_model=Dict[str, Any])
async def get_content(content_id: int):
    """
    Get a specific content analysis by ID
    """
    for content in MOCK_CONTENT:
        if content["id"] == content_id:
            return content
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Content with ID {content_id} not found"
    )

@router.get("/platforms", response_model=List[str])
async def get_platforms():
    """
    Get list of available platforms
    """
    platforms = list(set(content["platform"] for content in MOCK_CONTENT))
    return platforms

@router.get("/formats", response_model=List[str])
async def get_formats():
    """
    Get list of available content formats
    """
    formats = list(set(content["format"] for content in MOCK_CONTENT))
    return formats

@router.get("/types", response_model=List[str])
async def get_content_types():
    """
    Get list of available content types
    """
    content_types = list(set(content["content_type"] for content in MOCK_CONTENT))
    return content_types

@router.get("/hooks", response_model=List[str])
async def get_hook_styles():
    """
    Get list of available hook styles
    """
    hook_styles = list(set(content["hook_style"] for content in MOCK_CONTENT))
    return hook_styles

@router.get("/performance/{content_id}", response_model=Dict[str, Any])
async def get_content_performance(content_id: int):
    """
    Get detailed performance metrics for a specific content
    """
    for content in MOCK_CONTENT:
        if content["id"] == content_id:
            # Add additional performance data
            performance = {
                "id": content["id"],
                "title": content["title"],
                "platform": content["platform"],
                "format": content["format"],
                "publish_date": content["publish_date"],
                "metrics": {
                    "engagement": content["engagement"],
                    "impressions": content["impressions"],
                    "engagement_rate": f"{(content['engagement'] / content['impressions'] * 100):.1f}%",
                    "likes": int(content["engagement"] * 0.85),
                    "comments": int(content["engagement"] * 0.08),
                    "shares": int(content["engagement"] * 0.07)
                },
                "performance_score": content["performance"],
                "audience_demographics": {
                    "age_groups": [
                        {"group": "18-24", "percentage": "45%"},
                        {"group": "25-34", "percentage": "32%"},
                        {"group": "35-44", "percentage": "15%"},
                        {"group": "45+", "percentage": "8%"}
                    ],
                    "gender": [
                        {"group": "Female", "percentage": "73%"},
                        {"group": "Male", "percentage": "25%"},
                        {"group": "Other", "percentage": "2%"}
                    ],
                    "locations": [
                        {"location": "United States", "percentage": "42%"},
                        {"location": "India", "percentage": "15%"},
                        {"location": "UK", "percentage": "12%"},
                        {"location": "Other", "percentage": "31%"}
                    ]
                },
                "engagement_timeline": [
                    {"day": 1, "engagement": int(content["engagement"] * 0.45)},
                    {"day": 2, "engagement": int(content["engagement"] * 0.25)},
                    {"day": 3, "engagement": int(content["engagement"] * 0.15)},
                    {"day": 7, "engagement": int(content["engagement"] * 0.10)},
                    {"day": 14, "engagement": int(content["engagement"] * 0.05)}
                ]
            }
            return performance
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Content with ID {content_id} not found"
    )

@router.post("/analyze", response_model=Dict[str, Any])
async def analyze_content(
    platform: str,
    content_url: str,
    content_type: Optional[str] = None
):
    """
    Analyze a piece of content from a URL
    """
    # In a real implementation, this would call an AI service to analyze the content
    # For now, we'll return a mock analysis
    
    mock_analysis = {
        "id": len(MOCK_CONTENT) + 1,
        "title": "New Analyzed Content",
        "platform": platform,
        "format": "Unknown" if not content_type else content_type,
        "url": content_url,
        "analysis_date": datetime.now().isoformat(),
        "hook_style": "Informative",
        "content_type": "Unknown" if not content_type else content_type,
        "tone_of_voice": "Neutral",
        "key_triggers": ["Informative", "Educational"],
        "estimated_performance": {
            "engagement": 75,
            "reach": 70,
            "conversion": 65
        },
        "recommendations": [
            "Add a stronger hook at the beginning",
            "Include more visual elements",
            "End with a clear call-to-action"
        ]
    }
    
    return mock_analysis

@router.post("/upload", response_model=Dict[str, Any])
async def upload_content_for_analysis(
    file: UploadFile = File(...),
    platform: str = Query(...),
    content_type: Optional[str] = None
):
    """
    Upload and analyze a content file (image, video, text)
    """
    # In a real implementation, this would save the file and call an AI service
    # For now, we'll return a mock analysis
    
    mock_analysis = {
        "id": len(MOCK_CONTENT) + 1,
        "filename": file.filename,
        "content_type": file.content_type,
        "platform": platform,
        "format": content_type if content_type else "Unknown",
        "analysis_date": datetime.now().isoformat(),
        "estimated_performance": {
            "engagement": 70,
            "reach": 65,
            "conversion": 60
        },
        "recommendations": [
            "Optimize the content format for better engagement",
            "Consider adding trending keywords",
            "Improve visual quality if applicable"
        ]
    }
    
    return mock_analysis
