from pydantic import BaseModel, Field, EmailStr
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum

# Enums for common values
class Platform(str, Enum):
    INSTAGRAM = "Instagram"
    YOUTUBE = "YouTube"
    TWITTER = "Twitter"
    LINKEDIN = "LinkedIn"
    REDDIT = "Reddit"
    TIKTOK = "TikTok"
    PINTEREST = "Pinterest"
    WEBSITE = "Website"
    GOOGLE_TRENDS = "Google Trends"

class ContentFormat(str, Enum):
    IMAGE = "Image"
    VIDEO = "Video"
    REELS = "Reels"
    SHORT = "Short"
    LONG_FORM = "Long-form"
    CAROUSEL = "Carousel"
    THREAD = "Thread"
    ARTICLE = "Article"
    BLOG_POST = "Blog Post"
    INFOGRAPHIC = "Infographic"
    STORY = "Story"

class ContentType(str, Enum):
    TUTORIAL = "Tutorial"
    HOW_TO = "How-to"
    EDUCATIONAL = "Educational"
    PROMOTIONAL = "Promotional"
    REVIEW = "Review"
    PRODUCT_REVIEW = "Product Review"
    TESTIMONIAL = "Testimonial"
    CHALLENGE = "Challenge"
    BEHIND_THE_SCENES = "Behind the Scenes"
    USER_GENERATED = "User-generated"

class HookStyle(str, Enum):
    QUESTION = "Question"
    CHALLENGE = "Challenge"
    STATISTIC = "Statistic"
    STORY = "Story"
    MYTH_BUSTING = "Myth-busting"
    BEFORE_AFTER = "Before/After"
    REVIEW = "Review"
    INFORMATIVE = "Informative"

class Sentiment(str, Enum):
    POSITIVE = "Positive"
    NEGATIVE = "Negative"
    NEUTRAL = "Neutral"
    MIXED = "Mixed"

class Volume(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
    VERY_HIGH = "Very High"
    VERY_LOW = "Very Low"

class Opportunity(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"
    VERY_HIGH = "Very High"
    VERY_LOW = "Very Low"

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"

# Base Models
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    role: UserRole = UserRole.USER

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    created_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class TrendBase(BaseModel):
    topic: str
    platform: Platform
    growth: str
    sentiment: Sentiment
    volume: Volume
    category: str
    related_keywords: List[str]

class TrendCreate(TrendBase):
    pass

class TrendResponse(TrendBase):
    id: int
    created_at: datetime

class TrendAnalysis(TrendResponse):
    audience_demographics: Dict[str, Any]
    content_formats: List[Dict[str, str]]
    best_posting_times: List[Dict[str, str]]
    similar_trends: List[Dict[str, Any]]

class ContentBase(BaseModel):
    title: str
    platform: Platform
    format: ContentFormat
    engagement: int
    impressions: int
    publish_date: str
    best_time: str
    hook_style: HookStyle
    content_type: ContentType
    tone_of_voice: str
    key_triggers: List[str]
    performance: Dict[str, int]

class ContentCreate(ContentBase):
    pass

class ContentResponse(ContentBase):
    id: int

class ContentPerformance(BaseModel):
    id: int
    title: str
    platform: Platform
    format: ContentFormat
    publish_date: str
    metrics: Dict[str, Any]
    performance_score: Dict[str, int]
    audience_demographics: Dict[str, Any]
    engagement_timeline: List[Dict[str, Any]]

class ContentAnalysis(BaseModel):
    id: int
    title: Optional[str]
    platform: Platform
    format: Optional[ContentFormat]
    url: Optional[str]
    analysis_date: datetime
    hook_style: Optional[HookStyle]
    content_type: Optional[ContentType]
    tone_of_voice: Optional[str]
    key_triggers: List[str]
    estimated_performance: Dict[str, int]
    recommendations: List[str]

class ContentIdeaBase(BaseModel):
    title: str
    format: str
    platform: str
    estimated_engagement: str
    target_audience: str
    key_points: List[str]

class ContentIdeaCreate(ContentIdeaBase):
    pass

class ContentIdeaResponse(ContentIdeaBase):
    id: int

class CalendarEventBase(BaseModel):
    title: str
    date: str
    platform: Platform
    format: str
    status: str

class CalendarEventCreate(CalendarEventBase):
    pass

class CalendarEventResponse(CalendarEventBase):
    id: int

class StrategyBase(BaseModel):
    name: str
    industry: str
    target_audience: List[str]
    goals: List[str]
    post_frequency: int

class StrategyCreate(StrategyBase):
    additional_requirements: Optional[str] = None

class StrategyResponse(StrategyBase):
    id: int
    created_at: datetime
    content_ideas: List[ContentIdeaResponse]
    calendar_events: List[CalendarEventResponse]
    insights: Dict[str, Any]

class CompetitorBase(BaseModel):
    name: str
    industry: str
    platforms: List[str]
    handles: Dict[str, str]

class CompetitorCreate(CompetitorBase):
    pass

class CompetitorResponse(CompetitorBase):
    id: int
    post_frequency: str
    engagement: str
    top_content: str
    strengths: List[str]
    weaknesses: List[str]

class CompetitorContentBase(BaseModel):
    competitor_id: int
    competitor: str
    title: str
    platform: Platform
    format: str
    date: str
    engagement: int
    engagement_rate: str
    likes: int
    comments: int
    shares: int

class CompetitorContentCreate(CompetitorContentBase):
    pass

class CompetitorContentResponse(CompetitorContentBase):
    id: int

class ContentGapBase(BaseModel):
    topic: str
    opportunity: Opportunity
    competitor_coverage: str
    related_keywords: List[str]
    suggested_formats: List[str]

class ContentGapCreate(ContentGapBase):
    pass

class ContentGapResponse(ContentGapBase):
    id: int

class CompetitorAnalysis(BaseModel):
    name: str
    platforms: List[str]
    handles: Dict[str, str]
    analysis_date: datetime
    post_frequency: str
    engagement: str
    audience_demographics: Dict[str, Any]
    content_strategy: Dict[str, Any]
    strengths: List[str]
    weaknesses: List[str]
    recommendations: List[str]

class CompetitorBenchmark(BaseModel):
    industry: str
    benchmark_date: datetime
    engagement_benchmarks: Dict[str, Any]
    content_benchmarks: Dict[str, Any]
    audience_benchmarks: Dict[str, Any]
