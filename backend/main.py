"""
Story Generator API

A FastAPI application that generates children's stories with accompanying images
using Google's Gemini AI models. The API creates 8-part stories with magical themes
suitable for children aged 4-12, generating both text content and illustrations.

Features:
- Story generation using Gemini 2.5 Flash
- Image generation using Gemini 2.0 Flash Preview
- Fallback to placeholder images when quota is exhausted
- CORS enabled for frontend integration
- Comprehensive error handling and logging
"""

import os
import re
import base64
import json
import logging
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

from google import genai
from google.genai import types
from dotenv import load_dotenv

# Load environment variables


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s -   %(levelname)s   -   %(message)s'
)

logger = logging.getLogger(__name__)

# Suppress verbose Google client logs
logging.getLogger("root").setLevel(logging.WARNING)

# Initialize FastAPI app


# Configure CORS


# Gemini API Key


if not GEMINI_API_KEY:
    logger.error("GEMINI_API_KEY environment variable is required")
    raise ValueError("GEMINI_API_KEY environment variable is required")

# Initialize Gemini client

logger.info("Gemini client initialized successfully")

# Pydantic models











# Utility functions
def parse_structured_story(parts_data: List[dict]) -> List[str]:
    """Parse the structured story into text parts"""
    

def create_placeholder_image(part_number: int) -> str:
    """Create a colorful placeholder image when image generation fails"""
    colors = ['#ff6b6b', '#4ecdc4', '#45b7d1', '#96ceb4', '#ffeaa7', '#dda0dd', '#98d8c8', '#f7dc6f']
    color = colors[part_number % len(colors)]
    
    svg = f'''
    <svg width="400" height="400" xmlns="http://www.w3.org/2000/svg">
        <defs>
            <linearGradient id="grad{part_number}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" style="stop-color:{color};stop-opacity:0.8" />
                <stop offset="100%" style="stop-color:#ffffff;stop-opacity:0.6" />
            </linearGradient>
        </defs>
        <rect width="400" height="400" fill="url(#grad{part_number})"/>
        <circle cx="200" cy="150" r="30" fill="#ffffff" opacity="0.7"/>
        <circle cx="150" cy="250" r="20" fill="#ffffff" opacity="0.5"/>
        <circle cx="250" cy="280" r="25" fill="#ffffff" opacity="0.6"/>
        <text x="200" y="350" font-family="Arial, sans-serif" font-size="18" fill="#333" text-anchor="middle" font-weight="bold">Story Part {part_number}</text>
    </svg>
    '''
    
    return f"data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"

def generate_image_for_text(text: str, story_theme: str, part_number: int) -> str:
    """Generate an image based on the story text using Gemini image generation"""
    # Remove markdown formatting for cleaner image generation
    clean_text = re.sub(r'[#*]', '', text).strip()
    
    image_prompt = f"""
    Create a beautiful, child-friendly illustration for part {part_number} of a children's story about {story_theme}.
    
    Scene description: {clean_text[:300]}
    
    Style requirements:
    - Colorful and magical
    - Suitable for children aged 4-12
    - Warm and inviting atmosphere
    - Digital art style with soft lighting
    - Vibrant, cheerful colors
    - High quality illustration
    - Storybook illustration style
    
    Make sure the image clearly represents the key elements and mood of this story part.
    """
    
    try:
        logger.info(f"Generating image for part {part_number}")
        
        # Call Gemini image generation API
        
        
        if response.candidates and len(response.candidates) > 0:
            for part in response.candidates[0].content.parts:
                if part.text is not None:
                    logger.debug(f"Image description: {part.text[:100]}")
                
                # Successful image
                elif part.inline_data is not None:
                    # Convert image data to base64
                    


            
            logger.warning(f"No image data found in response for part {part_number}")
            return create_placeholder_image(part_number)
        
        logger.warning(f"No candidates found in response for part {part_number}")
        return create_placeholder_image(part_number)
        
    except Exception as e:
        logger.error(f"Error generating image for part {part_number}: {str(e)}")
        return create_placeholder_image(part_number)


async def _generate_story_content(prompt: str) -> dict:
    """Generate story content using Gemini API"""
    system_instruction = """
    You are a creative children's story writer. Create engaging, magical, and age-appropriate stories 
    that are perfect for children aged 4-12. 
    
    Requirements:
    1. Create exactly 8 parts for the story
    2. Each part should be 2-4 sentences long
    3. Use vivid, descriptive language that can be easily illustrated
    4. Include magical elements and positive themes
    5. Ensure a clear story arc with beginning, middle, and end
    6. Make each part engaging and suitable for children
    7. Use markdown formatting: ## for headers, **text** for bold emphasis
    8. Each part should flow naturally to the next
    
    The story should have:
    - Interesting characters and adventures
    - Educational and inspiring themes
    - Vivid descriptions perfect for illustration
    - A satisfying conclusion
    """
    
    story_prompt = f"""
    Create a magical children's story based on this idea: {prompt}
    
    CRITICAL: Return ONLY valid JSON. Do NOT use string concatenation with + operators.
    
    Return your response as a valid JSON object with this exact structure:
    {{
        "title": "Story Title Here",
        "parts": [
            {{"part_number": 1, "content": "## Part 1 Title\\n\\nStory content with **bold text** here. Keep each content as one continuous string without + operators."}},
            {{"part_number": 2, "content": "## Part 2 Title\\n\\nMore story content in one string..."}},
            {{"part_number": 3, "content": "## Part 3 Title\\n\\nContinue the story..."}},
            {{"part_number": 4, "content": "## Part 4 Title\\n\\nMiddle of the adventure..."}},
            {{"part_number": 5, "content": "## Part 5 Title\\n\\nBuilding to climax..."}},
            {{"part_number": 6, "content": "## Part 6 Title\\n\\nThe climax moment..."}},
            {{"part_number": 7, "content": "## Part 7 Title\\n\\nResolution begins..."}},
            {{"part_number": 8, "content": "## Part 8 Title\\n\\nHappy ending conclusion..."}}
        ]
    }}
    
    Requirements:
    - Create exactly 8 parts as shown above
    - Each content must be ONE continuous string (no + concatenation)
    - Each part should be 2-4 sentences
    - Use markdown: ## for headers, **text** for bold
    - Make it engaging for children aged 4-12
    - Each part should be descriptive for illustration
    - Return ONLY the JSON, no extra text or markdown formatting
    """
    
    
    
    return 

def _parse_story_response(response) -> dict:
    """Parse the Gemini response into structured story data"""
    try:
        # Clean the response text to ensure it's valid JSON
        response_text = response.text.strip()
        
        # Remove markdown code block formatting if present
        if response_text.startswith('```json'):

        elif response_text.startswith('```'):

        
        # Fix JavaScript-style string concatenation that Gemini sometimes generates
        
        
        logger.debug(f"Cleaned response: {response_text[:200]}")
        
        return json.loads(response_text)
        
    except json.JSONDecodeError as e:
        logger.error(f"JSON parsing error: {e}")
        logger.debug(f"Raw response: {response.text}")
        
        # Fallback: create a story from the raw text
        logger.info("Falling back to text parsing")
        paragraphs = [p.strip() for p in response.text.split('\n\n') if p.strip()]
        
        # Create fallback story structure
        fallback_parts = []
        





        
        return {
            "title": "A Magical Adventure",
            "parts": fallback_parts
        }
    
    except Exception as e:
        logger.error(f"Unexpected error parsing response: {e}")
        raise HTTPException(status_code=500, detail=f"Failed to parse story structure: {str(e)}")

def _ensure_eight_parts(parts_data: List[dict]) -> List[dict]:
    """Ensure the story has exactly 8 parts"""
    if len(parts_data) == 8:
        return parts_data
    
    logger.warning(f"Generated {len(parts_data)} parts instead of 8")
    
    if len(parts_data) < 8:
        # Add additional parts
        



    else:
        # Trim to 8 parts
        
    
    return parts_data

async def _generate_story_images(story_parts: List[str], prompt: str) -> List[StoryPart]:
    """Generate images for each story part"""
    story_response_parts = []
    max_image_calls = min(8, 15 - 1)  # Reserve 1 call for story generation
    quota_exhausted = False
    
    for i, part_text in enumerate(story_parts[:max_image_calls]):
        if quota_exhausted:
            logger.info(f"Skipping image generation for part {i+1} due to quota exhaustion")
            image_data = create_placeholder_image(i+1)
        else:
            try:
                image_data = generate_image_for_text(part_text, prompt, i+1)
                
                # Check if we got a placeholder (indicates quota exhaustion)
                if image_data.startswith("data:image/svg+xml"):
                    quota_exhausted = True
                    
            except Exception as e:
                error_message = str(e)
                if any(keyword in error_message.lower() for keyword in ["429", "resource_exhausted", "quota"]):
                    logger.warning("API quota exhausted - will use placeholders for remaining images")
                    quota_exhausted = True
                else:
                    logger.error(f"Error generating image for part {i+1}: {e}")
                
                image_data = create_placeholder_image(i+1)
        
        story_response_parts.append(StoryPart(
            text=part_text,
            image=image_data
        ))
    
    images_generated = sum(1 for part in story_response_parts if part.image.startswith('data:image/png'))
    placeholders_used = len(story_response_parts) - images_generated
    
    logger.info(f"Generated {len(story_response_parts)} story parts")
    logger.info(f"Real images: {images_generated}, Placeholders: {placeholders_used}")
    
    return story_response_parts


# API endpoints










if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
