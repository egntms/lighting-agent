from pydantic import create_model, Field, BaseModel
from typing import Optional, Dict, Type

def build_dynamic_schema(field_config: Dict[str, str]) -> Type[BaseModel]:
    """
    Dynamically creates a Pydantic class based on the user's Streamlit selection.
    """
    model_fields = {}

    # Map string types to actual Python types
    type_map = {
        "str": str,
        "int": int,
        "float": float
    }

    # Build the fields requested by user
    for field_name, type_str in field_config.items():
        py_type = type_map.get(type_str, str) # Default to str
        model_fields[field_name] = (Optional[py_type], Field(None, description=f"Extract {field_name}"))

    # Always include the Core Fields (URL, Image, Name)
    model_fields['product_name'] = (str, Field(..., description="The main product name"))
    model_fields['image_url'] = (str, Field(..., description="The URL of the main product image"))
    model_fields['product_url'] = (str, Field(..., description="The URL of the product page"))

    # Generate the Class
    DynamicFixture = create_model('DynamicFixture', **model_fields)
    
    return DynamicFixture