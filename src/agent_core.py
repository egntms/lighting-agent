import time
from .schema_generator import build_dynamic_schema
from .vision_engine import verify_shape_match

class LightingAgent:
    def __init__(self):
        print("🤖 Agent Initialized")

    def run_mission(self, mission_profile: dict):
        target_url = mission_profile['url']
        field_config = mission_profile['schema_config']
        ref_image_path = mission_profile.get('reference_image')

        print(f"🚀 Mission Start: Targeting {target_url}")
        
        # 1. Build Schema
        DataSchema = build_dynamic_schema(field_config)
        
        # 2. SIMULATED BROWSING (Mock Data for Testing)
        print("🌍 Navigating to website...")
        time.sleep(1) 
        
        # We pretend we scraped this 'Round' light from Astro
        extracted_data = {
            "product_name": "Minima Round Fixed",
            "image_url": "https://images.astro-lighting.com/product/1249016_main.jpg", 
            "product_url": target_url,
            "lumens": 950,
            "cut_out": "75mm",
            "wattage": 8.5
        }

        # 3. Visual Check
        verification_result = "N/A"
        similarity_score = 0.0

        if ref_image_path:
            print(f"👁️ Verifying image against reference...")
            status, score = verify_shape_match(
                reference_path=ref_image_path,
                scraped_image_url=extracted_data['image_url']
            )
            verification_result = status
            similarity_score = score
        
        # 4. Package Result
        return {
            **extracted_data,
            "verification_status": verification_result,
            "visual_score": round(similarity_score, 4)
        }

def execute_agent(mission_profile):
    agent = LightingAgent()
    return agent.run_mission(mission_profile)