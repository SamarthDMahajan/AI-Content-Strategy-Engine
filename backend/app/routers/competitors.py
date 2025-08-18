from fastapi import APIRouter, Depends, HTTPException, Query, status, Body
from typing import List, Optional, Dict, Any
from datetime import datetime
import json

# Create router
router = APIRouter()

# Mock data for competitors
MOCK_COMPETITORS = [
    {
        "id": 1,
        "name": "GlowSkin",
        "industry": "Skincare",
        "platforms": ["Instagram", "YouTube", "Website"],
        "post_frequency": "High (5-7 posts/week)",
        "engagement": "High",
        "top_content": "Tutorial videos, Before/After posts",
        "strengths": ["Visual content", "Influencer partnerships", "User testimonials"],
        "weaknesses": ["Limited educational content", "Low blog activity"],
        "handles": {
            "instagram": "@glowskin",
            "youtube": "GlowSkin Official",
            "website": "glowskin.com"
        }
    },
    {
        "id": 2,
        "name": "EcoBeauty",
        "industry": "Skincare",
        "platforms": ["Instagram", "Twitter", "Website", "LinkedIn"],
        "post_frequency": "Medium (3-4 posts/week)",
        "engagement": "Medium",
        "top_content": "Sustainability posts, Product launches",
        "strengths": ["Brand storytelling", "Eco-friendly messaging", "Community engagement"],
        "weaknesses": ["Inconsistent posting", "Limited video content"],
        "handles": {
            "instagram": "@ecobeauty",
            "twitter": "@ecobeauty",
            "website": "ecobeauty.com",
            "linkedin": "EcoBeauty"
        }
    },
    {
        "id": 3,
        "name": "DermExpert",
        "industry": "Skincare",
        "platforms": ["YouTube", "Website", "Instagram"],
        "post_frequency": "Medium (3-4 posts/week)",
        "engagement": "Very High",
        "top_content": "Expert advice videos, Ingredient breakdowns",
        "strengths": ["Scientific authority", "Educational content", "Consistent branding"],
        "weaknesses": ["Limited platform presence", "Low community interaction"],
        "handles": {
            "youtube": "DermExpert",
            "website": "dermexpert.com",
            "instagram": "@dermexpert"
        }
    }
]

# Mock data for competitor content performance
MOCK_CONTENT_PERFORMANCE = [
    {
        "id": 1,
        "competitor_id": 1,
        "competitor": "GlowSkin",
        "title": "10-Minute Glass Skin Routine",
        "platform": "Instagram",
        "format": "Reels",
        "date": "2025-08-10",
        "engagement": 45600,
        "engagement_rate": "8.2%",
        "likes": 42300,
        "comments": 3300,
        "shares": 5200
    },
    {
        "id": 2,
        "competitor_id": 1,
        "competitor": "GlowSkin",
        "title": "Summer Skincare Essentials",
        "platform": "YouTube",
        "format": "Long-form",
        "date": "2025-08-05",
        "engagement": 38200,
        "engagement_rate": "7.5%",
        "likes": 35000,
        "comments": 1200,
        "shares": 2000
    },
    {
        "id": 3,
        "competitor_id": 2,
        "competitor": "EcoBeauty",
        "title": "Sustainable Packaging Initiative",
        "platform": "LinkedIn",
        "format": "Article",
        "date": "2025-08-12",
        "engagement": 12500,
        "engagement_rate": "4.2%",
        "likes": 10800,
        "comments": 850,
        "shares": 850
    },
    {
        "id": 4,
        "competitor_id": 3,
        "competitor": "DermExpert",
        "title": "The Truth About Retinol",
        "platform": "YouTube",
        "format": "Long-form",
        "date": "2025-08-08",
        "engagement": 62400,
        "engagement_rate": "9.1%",
        "likes": 58000,
        "comments": 2400,
        "shares": 2000
    }
]

# Mock data for content gaps
MOCK_CONTENT_GAPS = [
    {
        "id": 1,
        "topic": "Skincare for Sensitive Skin",
        "opportunity": "High",
        "competitor_coverage": "Low",
        "related_keywords": ["hypoallergenic", "fragrance-free", "dermatologist tested"],
        "suggested_formats": ["How-to Guide", "Expert Interview", "Product Comparison"]
    },
    {
        "id": 2,
        "topic": "Men's Skincare Routines",
        "opportunity": "Very High",
        "competitor_coverage": "Very Low",
        "related_keywords": ["men skincare", "grooming", "beard care"],
        "suggested_formats": ["Quick Tutorial", "Myth-busting", "Beginner's Guide"]
    },
    {
        "id": 3,
        "topic": "Ingredient Deep Dives",
        "opportunity": "Medium",
        "competitor_coverage": "Medium",
        "related_keywords": ["skincare ingredients", "active ingredients", "formulation"],
        "suggested_formats": ["Educational Series", "Infographics", "Expert Analysis"]
    }
]

@router.get("/", response_model=List[Dict[str, Any]])
async def get_competitors(
    industry: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get list of competitors with optional filtering
    """
    filtered_competitors = MOCK_COMPETITORS

    # Apply filters
    if industry:
        filtered_competitors = [c for c in filtered_competitors if c["industry"].lower() == industry.lower()]
    
    # Apply limit
    filtered_competitors = filtered_competitors[:limit]
    
    return filtered_competitors

@router.get("/{competitor_id}", response_model=Dict[str, Any])
async def get_competitor(competitor_id: int):
    """
    Get a specific competitor by ID
    """
    for competitor in MOCK_COMPETITORS:
        if competitor["id"] == competitor_id:
            return competitor
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Competitor with ID {competitor_id} not found"
    )

@router.post("/", response_model=Dict[str, Any])
async def add_competitor(
    name: str = Body(...),
    industry: str = Body(...),
    platforms: List[str] = Body(...),
    handles: Dict[str, str] = Body(...)
):
    """
    Add a new competitor to track
    """
    new_competitor = {
        "id": len(MOCK_COMPETITORS) + 1,
        "name": name,
        "industry": industry,
        "platforms": platforms,
        "post_frequency": "Unknown",
        "engagement": "Unknown",
        "top_content": "",
        "strengths": [],
        "weaknesses": [],
        "handles": handles,
        "created_at": datetime.now().isoformat()
    }
    
    # In a real implementation, this would be added to a database
    # For now, we'll just return the new competitor
    
    return new_competitor

@router.put("/{competitor_id}", response_model=Dict[str, Any])
async def update_competitor(
    competitor_id: int,
    name: Optional[str] = Body(None),
    industry: Optional[str] = Body(None),
    platforms: Optional[List[str]] = Body(None),
    handles: Optional[Dict[str, str]] = Body(None),
    strengths: Optional[List[str]] = Body(None),
    weaknesses: Optional[List[str]] = Body(None)
):
    """
    Update a competitor's information
    """
    # Find the competitor
    competitor = None
    for c in MOCK_COMPETITORS:
        if c["id"] == competitor_id:
            competitor = c
            break
    
    if not competitor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Competitor with ID {competitor_id} not found"
        )
    
    # Update fields if provided
    updated_competitor = competitor.copy()
    
    if name:
        updated_competitor["name"] = name
    
    if industry:
        updated_competitor["industry"] = industry
    
    if platforms:
        updated_competitor["platforms"] = platforms
    
    if handles:
        updated_competitor["handles"] = handles
    
    if strengths:
        updated_competitor["strengths"] = strengths
    
    if weaknesses:
        updated_competitor["weaknesses"] = weaknesses
    
    # In a real implementation, this would update the database
    # For now, we'll just return the updated competitor
    
    return updated_competitor

@router.delete("/{competitor_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_competitor(competitor_id: int):
    """
    Delete a competitor
    """
    # Find the competitor
    competitor = None
    for c in MOCK_COMPETITORS:
        if c["id"] == competitor_id:
            competitor = c
            break
    
    if not competitor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Competitor with ID {competitor_id} not found"
        )
    
    # In a real implementation, this would delete from the database
    # For now, we'll just return a success status code
    
    return None

@router.get("/{competitor_id}/content", response_model=List[Dict[str, Any]])
async def get_competitor_content(
    competitor_id: int,
    platform: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get content performance for a specific competitor
    """
    # Find the competitor
    competitor = None
    for c in MOCK_COMPETITORS:
        if c["id"] == competitor_id:
            competitor = c
            break
    
    if not competitor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Competitor with ID {competitor_id} not found"
        )
    
    # Filter content by competitor
    filtered_content = [c for c in MOCK_CONTENT_PERFORMANCE if c["competitor_id"] == competitor_id]
    
    # Apply platform filter if provided
    if platform:
        filtered_content = [c for c in filtered_content if c["platform"].lower() == platform.lower()]
    
    # Apply limit
    filtered_content = filtered_content[:limit]
    
    return filtered_content

@router.get("/content/top", response_model=List[Dict[str, Any]])
async def get_top_performing_content(
    industry: Optional[str] = None,
    platform: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get top performing content across all competitors
    """
    filtered_content = MOCK_CONTENT_PERFORMANCE
    
    # Apply industry filter if provided
    if industry:
        # Get competitor IDs in the industry
        competitor_ids = [c["id"] for c in MOCK_COMPETITORS if c["industry"].lower() == industry.lower()]
        filtered_content = [c for c in filtered_content if c["competitor_id"] in competitor_ids]
    
    # Apply platform filter if provided
    if platform:
        filtered_content = [c for c in filtered_content if c["platform"].lower() == platform.lower()]
    
    # Sort by engagement rate (descending)
    filtered_content = sorted(
        filtered_content,
        key=lambda x: float(x["engagement_rate"].strip('%')),
        reverse=True
    )
    
    # Apply limit
    filtered_content = filtered_content[:limit]
    
    return filtered_content

@router.get("/gaps", response_model=List[Dict[str, Any]])
async def get_content_gaps(
    opportunity: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get content gap opportunities
    """
    filtered_gaps = MOCK_CONTENT_GAPS
    
    # Apply opportunity filter if provided
    if opportunity:
        filtered_gaps = [g for g in filtered_gaps if g["opportunity"].lower() == opportunity.lower()]
    
    # Apply limit
    filtered_gaps = filtered_gaps[:limit]
    
    return filtered_gaps

@router.post("/analyze", response_model=Dict[str, Any])
async def analyze_competitor(
    name: str = Body(...),
    platforms: List[str] = Body(...),
    handles: Dict[str, str] = Body(...)
):
    """
    Analyze a new competitor based on their social media handles
    """
    # In a real implementation, this would call external APIs to analyze the competitor
    # For now, we'll return a mock analysis
    
    mock_analysis = {
        "name": name,
        "platforms": platforms,
        "handles": handles,
        "analysis_date": datetime.now().isoformat(),
        "post_frequency": "Medium (3-5 posts/week)",
        "engagement": "Medium",
        "audience_demographics": {
            "age_groups": [
                {"group": "18-24", "percentage": "35%"},
                {"group": "25-34", "percentage": "42%"},
                {"group": "35-44", "percentage": "15%"},
                {"group": "45+", "percentage": "8%"}
            ],
            "gender": [
                {"gender": "Female", "percentage": "65%"},
                {"gender": "Male", "percentage": "32%"},
                {"gender": "Other", "percentage": "3%"}
            ]
        },
        "content_strategy": {
            "top_formats": [
                {"format": "Images", "percentage": "45%"},
                {"format": "Videos", "percentage": "30%"},
                {"format": "Carousels", "percentage": "25%"}
            ],
            "top_topics": [
                "Product showcases",
                "How-to tutorials",
                "User testimonials"
            ],
            "posting_times": [
                {"day": "Monday", "time": "6:00 PM - 8:00 PM"},
                {"day": "Wednesday", "time": "12:00 PM - 2:00 PM"},
                {"day": "Friday", "time": "9:00 AM - 11:00 AM"}
            ]
        },
        "strengths": [
            "Consistent visual branding",
            "Regular posting schedule",
            "Good engagement on tutorial content"
        ],
        "weaknesses": [
            "Limited educational content",
            "Low engagement on promotional posts",
            "Minimal community interaction"
        ],
        "recommendations": [
            "Focus on content gaps they're not addressing",
            "Analyze their top-performing content formats",
            "Consider their posting schedule when planning yours"
        ]
    }
    
    return mock_analysis

@router.get("/benchmark", response_model=Dict[str, Any])
async def benchmark_competitors(
    industry: Optional[str] = None
):
    """
    Get competitive benchmark data
    """
    # Filter competitors by industry if provided
    filtered_competitors = MOCK_COMPETITORS
    if industry:
        filtered_competitors = [c for c in filtered_competitors if c["industry"].lower() == industry.lower()]
    
    # In a real implementation, this would calculate actual benchmarks
    # For now, we'll return mock benchmark data
    
    mock_benchmark = {
        "industry": industry if industry else "All Industries",
        "benchmark_date": datetime.now().isoformat(),
        "engagement_benchmarks": {
            "average_engagement_rate": "5.8%",
            "top_performer": {
                "name": "DermExpert",
                "engagement_rate": "9.1%"
            },
            "by_platform": [
                {"platform": "Instagram", "average_rate": "6.2%"},
                {"platform": "YouTube", "average_rate": "8.3%"},
                {"platform": "Twitter", "average_rate": "3.5%"},
                {"platform": "LinkedIn", "average_rate": "4.2%"}
            ]
        },
        "content_benchmarks": {
            "average_posts_per_week": 4.2,
            "most_used_formats": [
                {"format": "Images", "percentage": "40%"},
                {"format": "Videos", "percentage": "35%"},
                {"format": "Articles", "percentage": "15%"},
                {"format": "Other", "percentage": "10%"}
            ],
            "most_engaging_topics": [
                "Educational content",
                "Before/After results",
                "Expert interviews",
                "User testimonials"
            ]
        },
        "audience_benchmarks": {
            "average_audience_size": 125000,
            "audience_growth_rate": "3.2% monthly",
            "primary_demographics": {
                "age_group": "25-34",
                "gender": "Female"
            }
        }
    }
    
    return mock_benchmark
