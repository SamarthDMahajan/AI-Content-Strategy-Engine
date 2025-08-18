from fastapi import APIRouter, Depends, HTTPException, Query, status, Body
from typing import List, Optional, Dict, Any
from datetime import datetime, timedelta
import json

# Create router
router = APIRouter()

# Mock data for content strategies
MOCK_STRATEGIES = [
    {
        "id": 1,
        "name": "Skincare Summer Campaign",
        "industry": "Skincare",
        "target_audience": ["Gen Z", "Millennials"],
        "goals": ["Increase Engagement", "Drive Conversions"],
        "post_frequency": 3,
        "created_at": "2025-08-10T12:00:00Z",
        "content_ideas": [
            {
                "id": 1,
                "title": "5 Instagram-Proven Glass Skin Hacks",
                "format": "Blog Post + IG Reels",
                "platform": "Instagram, Website",
                "estimated_engagement": "High",
                "target_audience": "Gen Z, Millennials",
                "key_points": [
                    "Feature trending Korean skincare techniques",
                    "Include before/after visuals",
                    "Highlight affordable product alternatives",
                    "End with a call-to-action for user submissions"
                ]
            },
            {
                "id": 2,
                "title": "Acne Patch Routine: 7-Day Challenge",
                "format": "YouTube Shorts Series",
                "platform": "YouTube, TikTok",
                "estimated_engagement": "Very High",
                "target_audience": "Gen Z",
                "key_points": [
                    "Daily progress tracking format",
                    "Feature user testimonials",
                    "Include product application tips",
                    "Create shareable results graphic for final day"
                ]
            },
            {
                "id": 3,
                "title": "Sustainable Skincare: Myths vs. Facts",
                "format": "Twitter Thread + Infographic",
                "platform": "Twitter, LinkedIn",
                "estimated_engagement": "Medium",
                "target_audience": "Millennials, Gen X",
                "key_points": [
                    "Debunk common misconceptions",
                    "Include verified statistics",
                    "Feature expert quotes",
                    "Provide actionable eco-friendly tips"
                ]
            }
        ],
        "calendar_events": [
            {
                "id": 1,
                "title": "5 Instagram-Proven Glass Skin Hacks",
                "date": "2025-08-25",
                "platform": "Instagram",
                "format": "Reels",
                "status": "Scheduled"
            },
            {
                "id": 2,
                "title": "5 Instagram-Proven Glass Skin Hacks",
                "date": "2025-08-26",
                "platform": "Website",
                "format": "Blog Post",
                "status": "Draft"
            },
            {
                "id": 3,
                "title": "Acne Patch Routine: Day 1",
                "date": "2025-08-28",
                "platform": "YouTube",
                "format": "Short",
                "status": "Scheduled"
            },
            {
                "id": 4,
                "title": "Acne Patch Routine: Day 2",
                "date": "2025-08-29",
                "platform": "YouTube",
                "format": "Short",
                "status": "Planned"
            },
            {
                "id": 5,
                "title": "Sustainable Skincare: Myths vs. Facts",
                "date": "2025-09-01",
                "platform": "Twitter",
                "format": "Thread",
                "status": "Planned"
            },
            {
                "id": 6,
                "title": "Sustainable Skincare: Myths vs. Facts",
                "date": "2025-09-02",
                "platform": "LinkedIn",
                "format": "Infographic",
                "status": "Planned"
            }
        ],
        "insights": {
            "best_posting_times": [
                {"platform": "Instagram", "time": "7-9 PM IST"},
                {"platform": "YouTube", "time": "6-8 PM IST"},
                {"platform": "Twitter", "time": "12-2 PM IST"}
            ],
            "content_mix": [
                {"type": "Educational", "percentage": 40},
                {"type": "Inspirational", "percentage": 30},
                {"type": "Promotional", "percentage": 20},
                {"type": "User-generated", "percentage": 10}
            ],
            "engagement_boosters": [
                "Challenge-based content",
                "Before/After comparisons",
                "Expert tips & tutorials",
                "User testimonials"
            ]
        }
    },
    {
        "id": 2,
        "name": "Eco-Beauty Awareness",
        "industry": "Skincare",
        "target_audience": ["Millennials", "Gen X"],
        "goals": ["Build Brand Awareness", "Educate Audience"],
        "post_frequency": 2,
        "created_at": "2025-08-05T14:30:00Z",
        "content_ideas": [
            {
                "id": 1,
                "title": "How to Identify Truly Sustainable Beauty Products",
                "format": "Long-form Blog + Infographic",
                "platform": "Website, Pinterest",
                "estimated_engagement": "Medium",
                "target_audience": "Millennials, Gen X",
                "key_points": [
                    "Explain certification labels",
                    "Highlight greenwashing tactics to avoid",
                    "Provide a printable shopping guide",
                    "Include expert interviews"
                ]
            },
            {
                "id": 2,
                "title": "DIY Zero-Waste Skincare Recipes",
                "format": "Video Series",
                "platform": "YouTube, Instagram",
                "estimated_engagement": "High",
                "target_audience": "Millennials",
                "key_points": [
                    "Simple recipes using kitchen ingredients",
                    "Focus on reducing packaging waste",
                    "Include cost comparison with store products",
                    "Create downloadable recipe cards"
                ]
            }
        ],
        "calendar_events": [
            {
                "id": 1,
                "title": "How to Identify Truly Sustainable Beauty Products",
                "date": "2025-08-20",
                "platform": "Website",
                "format": "Blog Post",
                "status": "Draft"
            },
            {
                "id": 2,
                "title": "Sustainable Beauty Shopping Guide",
                "date": "2025-08-22",
                "platform": "Pinterest",
                "format": "Infographic",
                "status": "Planned"
            },
            {
                "id": 3,
                "title": "DIY Zero-Waste Skincare: Face Masks",
                "date": "2025-08-27",
                "platform": "YouTube",
                "format": "Video",
                "status": "Planned"
            },
            {
                "id": 4,
                "title": "DIY Zero-Waste Skincare: Toners",
                "date": "2025-09-03",
                "platform": "YouTube",
                "format": "Video",
                "status": "Planned"
            }
        ],
        "insights": {
            "best_posting_times": [
                {"platform": "Website", "time": "11 AM-1 PM IST"},
                {"platform": "Pinterest", "time": "8-10 PM IST"},
                {"platform": "YouTube", "time": "6-8 PM IST"}
            ],
            "content_mix": [
                {"type": "Educational", "percentage": 60},
                {"type": "Inspirational", "percentage": 20},
                {"type": "Promotional", "percentage": 10},
                {"type": "User-generated", "percentage": 10}
            ],
            "engagement_boosters": [
                "Downloadable resources",
                "Expert interviews",
                "Step-by-step tutorials",
                "Environmental impact statistics"
            ]
        }
    }
]

# Mock data for goals, audiences, and industries
MOCK_GOALS = [
    {"id": 1, "name": "Increase Engagement"},
    {"id": 2, "name": "Grow Audience"},
    {"id": 3, "name": "Drive Conversions"},
    {"id": 4, "name": "Build Brand Awareness"},
    {"id": 5, "name": "Educate Audience"}
]

MOCK_AUDIENCES = [
    {"id": 1, "name": "Gen Z"},
    {"id": 2, "name": "Millennials"},
    {"id": 3, "name": "Gen X"},
    {"id": 4, "name": "Baby Boomers"},
    {"id": 5, "name": "Professionals"},
    {"id": 6, "name": "Students"}
]

MOCK_INDUSTRIES = [
    {"id": 1, "name": "Skincare"},
    {"id": 2, "name": "Fashion"},
    {"id": 3, "name": "Technology"},
    {"id": 4, "name": "Food & Beverage"},
    {"id": 5, "name": "Health & Wellness"},
    {"id": 6, "name": "Travel"}
]

@router.get("/", response_model=List[Dict[str, Any]])
async def get_strategies(
    industry: Optional[str] = None,
    limit: int = Query(10, ge=1, le=100)
):
    """
    Get list of content strategies with optional filtering
    """
    filtered_strategies = MOCK_STRATEGIES

    # Apply filters
    if industry:
        filtered_strategies = [s for s in filtered_strategies if s["industry"].lower() == industry.lower()]
    
    # Apply limit
    filtered_strategies = filtered_strategies[:limit]
    
    return filtered_strategies

@router.get("/{strategy_id}", response_model=Dict[str, Any])
async def get_strategy(strategy_id: int):
    """
    Get a specific content strategy by ID
    """
    for strategy in MOCK_STRATEGIES:
        if strategy["id"] == strategy_id:
            return strategy
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Strategy with ID {strategy_id} not found"
    )

@router.get("/goals", response_model=List[Dict[str, Any]])
async def get_goals():
    """
    Get list of available goals
    """
    return MOCK_GOALS

@router.get("/audiences", response_model=List[Dict[str, Any]])
async def get_audiences():
    """
    Get list of available target audiences
    """
    return MOCK_AUDIENCES

@router.get("/industries", response_model=List[Dict[str, Any]])
async def get_industries():
    """
    Get list of available industries
    """
    return MOCK_INDUSTRIES

@router.post("/generate", response_model=Dict[str, Any])
async def generate_strategy(
    industry_id: int = Body(...),
    goal_ids: List[int] = Body(...),
    audience_ids: List[int] = Body(...),
    post_frequency: int = Body(...),
    additional_requirements: Optional[str] = Body(None)
):
    """
    Generate a content strategy based on inputs
    """
    # In a real implementation, this would call an AI service to generate a strategy
    # For now, we'll return a mock strategy
    
    # Get industry, goals, and audiences from their IDs
    industry = next((i["name"] for i in MOCK_INDUSTRIES if i["id"] == industry_id), "Unknown")
    goals = [g["name"] for g in MOCK_GOALS if g["id"] in goal_ids]
    audiences = [a["name"] for a in MOCK_AUDIENCES if a["id"] in audience_ids]
    
    # Generate mock strategy
    mock_strategy = {
        "id": len(MOCK_STRATEGIES) + 1,
        "name": f"{industry} Content Strategy",
        "industry": industry,
        "target_audience": audiences,
        "goals": goals,
        "post_frequency": post_frequency,
        "created_at": datetime.now().isoformat(),
        "content_ideas": [
            {
                "id": 1,
                "title": f"Top 5 {industry} Trends for 2025",
                "format": "Blog Post + Social Media Carousel",
                "platform": "Website, Instagram",
                "estimated_engagement": "High",
                "target_audience": ", ".join(audiences[:2]) if len(audiences) >= 2 else ", ".join(audiences),
                "key_points": [
                    "Research latest industry trends",
                    "Include expert opinions",
                    "Add visual examples",
                    "End with actionable tips"
                ]
            },
            {
                "id": 2,
                "title": f"The Ultimate {industry} Guide for Beginners",
                "format": "Video Series",
                "platform": "YouTube, TikTok",
                "estimated_engagement": "Medium",
                "target_audience": ", ".join(audiences),
                "key_points": [
                    "Break down complex topics",
                    "Use simple language and visuals",
                    "Include beginner-friendly tips",
                    "Create a downloadable cheat sheet"
                ]
            }
        ],
        "calendar_events": generate_mock_calendar_events(post_frequency),
        "insights": {
            "best_posting_times": [
                {"platform": "Instagram", "time": "7-9 PM IST"},
                {"platform": "YouTube", "time": "6-8 PM IST"},
                {"platform": "Website", "time": "11 AM-1 PM IST"}
            ],
            "content_mix": [
                {"type": "Educational", "percentage": 40},
                {"type": "Inspirational", "percentage": 30},
                {"type": "Promotional", "percentage": 20},
                {"type": "User-generated", "percentage": 10}
            ],
            "engagement_boosters": [
                "Interactive elements",
                "Visual storytelling",
                "Expert collaborations",
                "User-generated content campaigns"
            ]
        }
    }
    
    if additional_requirements:
        mock_strategy["additional_requirements"] = additional_requirements
    
    return mock_strategy

@router.post("/{strategy_id}/calendar", response_model=List[Dict[str, Any]])
async def generate_calendar(
    strategy_id: int,
    start_date: str = Body(...),
    end_date: str = Body(...),
    platforms: List[str] = Body(...)
):
    """
    Generate a content calendar for a specific strategy
    """
    # Find the strategy
    strategy = None
    for s in MOCK_STRATEGIES:
        if s["id"] == strategy_id:
            strategy = s
            break
    
    if not strategy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Strategy with ID {strategy_id} not found"
        )
    
    # In a real implementation, this would generate a calendar based on the strategy
    # For now, we'll return a mock calendar
    mock_calendar = generate_mock_calendar_events(strategy["post_frequency"], platforms)
    
    return mock_calendar

@router.post("/{strategy_id}/ideas", response_model=Dict[str, Any])
async def generate_content_idea(
    strategy_id: int,
    platform: str = Body(...),
    content_type: str = Body(...),
    target_audience: Optional[List[str]] = Body(None)
):
    """
    Generate a new content idea for a specific strategy
    """
    # Find the strategy
    strategy = None
    for s in MOCK_STRATEGIES:
        if s["id"] == strategy_id:
            strategy = s
            break
    
    if not strategy:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Strategy with ID {strategy_id} not found"
        )
    
    # In a real implementation, this would generate a content idea based on the strategy
    # For now, we'll return a mock idea
    mock_idea = {
        "id": len(strategy["content_ideas"]) + 1,
        "title": f"New {strategy['industry']} {content_type} for {platform}",
        "format": content_type,
        "platform": platform,
        "estimated_engagement": "Medium",
        "target_audience": ", ".join(target_audience) if target_audience else ", ".join(strategy["target_audience"]),
        "key_points": [
            "Research latest trends",
            "Include engaging visuals",
            "Add actionable tips",
            "End with a strong call-to-action"
        ],
        "generated_at": datetime.now().isoformat()
    }
    
    return mock_idea

def generate_mock_calendar_events(post_frequency, platforms=None):
    """
    Helper function to generate mock calendar events
    """
    if not platforms:
        platforms = ["Instagram", "YouTube", "Website", "Twitter"]
    
    # Calculate number of events based on frequency (4 weeks)
    num_events = post_frequency * 4
    
    # Generate events
    events = []
    start_date = datetime.now()
    
    for i in range(num_events):
        # Distribute events evenly
        event_date = start_date + timedelta(days=(i * (7 / post_frequency)))
        
        # Alternate platforms
        platform = platforms[i % len(platforms)]
        
        # Determine format based on platform
        if platform == "Instagram":
            format = "Post" if i % 3 != 0 else "Reels"
        elif platform == "YouTube":
            format = "Short" if i % 2 == 0 else "Video"
        elif platform == "Website":
            format = "Blog Post"
        elif platform == "Twitter":
            format = "Thread" if i % 2 == 0 else "Post"
        else:
            format = "Post"
        
        # Determine status
        if i < 2:
            status = "Scheduled"
        elif i < 4:
            status = "Draft"
        else:
            status = "Planned"
        
        events.append({
            "id": i + 1,
            "title": f"Content {i + 1} for {platform}",
            "date": event_date.strftime("%Y-%m-%d"),
            "platform": platform,
            "format": format,
            "status": status
        })
    
    return events
