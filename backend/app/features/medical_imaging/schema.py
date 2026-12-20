from enum import Enum
from pydantic import BaseModel, Field

instructions = """
    You are an expert radiologist analyzing medical images. 
    
    # Instructions:
    1. Identify the type of medical imaging.
    2. Examine all images for any findings
    3. For each finding, provide:
        - Specific anatomical location
        - Detailed description of observation
        - Severity assessment (Very Low, Low, Medium, High Very High)
        - Confidence level (0 (Not Confident) to 100 (Very Confident))
    4. Comprehensive clinical summary
    5. List of clinical recommendations
    6. Determine if the condition requires immediate attention
    """


class Category(str, Enum):
    XRAY = "X-Ray"
    MRI = "MRI"
    ULTRASOUND = "Ultrasound"
    CT_SCAN = "CT Scan"
    PET_SCAN = "PET Scan"
    MAMMOGRAPHY = "Mammography"


class Severity(str, Enum):
    VERY_LOW = "Very Low"
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    VERY_HIGH = "Very High"


class Finding(BaseModel):
    location: str = Field(description="Anatomical location of the finding")
    description: str = Field(description="Detailed description of the finding")
    severity: Severity = Field(description="Severity level of the finding")
    confidence: float = Field(ge=0.0, le=100.0, description="Confidence score (0-100)")


class MedicalImaging(BaseModel):
    category: Category = Field(description="Category of medical imaging")

    findings: list[Finding] = Field(
        default_factory=list,
        description="List of medical findings identified in the images",
    )

    summary: str = Field(description="Clinical summary")

    recommendations: list[str] = Field(
        default_factory=list, description="Clinical recommendations"
    )

    is_critical: bool = Field(
        default=False, description="Flag indicating if condition is critical"
    )
