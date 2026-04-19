import ezdxf
from typing import Dict

class GarmentTemplateEngine:
    def __init__(self, output_file="pattern_output.dxf"):
        self.doc = ezdxf.new('R2010')
        self.msp = self.doc.modelspace()
        self.filename = output_file
        
    def create_tshirt_block(self, params: Dict[str, float]):
        """
        Generates a 2D T-shirt front panel based on parameters.
        params: { 'chest_width': float, 'body_length': float, 'shoulder_slope': float }
        """
        # Define base coordinates (Industrial Metric: mm)
        # Assuming origin (0,0) is at the center of the hem
        w = params.get('chest_width', 520) / 2  # Half width
        h = params.get('body_length', 700)
        s_slope = params.get('shoulder_slope', 40)
        neck_w = 90
        neck_d = 80

        # Points for the front panel (Right side)
        points = [
            (0, 0),             # Center Hem
            (w, 0),             # Side Hem
            (w, h * 0.6),       # Armhole bottom
            (w - 20, h - s_slope), # Shoulder point
            (neck_w, h),        # Neck point
            (0, h - neck_d),    # Center Neck (Deepest point)
        ]

        # Draw the pattern lines
        self.msp.add_lwpolyline(points)
        
        # Mirror for the left side
        left_points = [(-x, y) for x, y in points]
        self.msp.add_lwpolyline(left_points)
        
        # Add Industrial Annotations
        self.msp.add_text("FRONT PANEL - SIZE M", height=10).set_placement((0, h/2))
        self.msp.add_text("GRAIN LINE", height=5).set_placement((10, 50), rotation=90)
        
        self.doc.saveas(self.filename)
        print(f"Industrial DXF saved as {self.filename}")

# --- Example of AI Integration Logic ---
def ai_feature_mapping(ai_raw_data: Dict):
    """
    Simulates mapping AI 'Pixels' or 'Labels' to actual 'Millimeters'.
    If AI detects 'Oversized', we increase the width parameter.
    """
    base_params = {'chest_width': 500, 'body_length': 680, 'shoulder_slope': 35}
    
    if ai_raw_data.get('fit') == 'oversized':
        base_params['chest_width'] += 60  # Add 60mm for oversized look
        base_params['body_length'] += 40
        
    return base_params

if __name__ == "__main__":
    # 1. Mock AI Data from your Image Analysis
    mock_ai_results = {'category': 't-shirt', 'fit': 'oversized', 'neck': 'round'}
    
    # 2. Map AI detection to industrial measurements
    final_params = ai_feature_mapping(mock_ai_results)
    
    # 3. Generate the CAD File
    engine = GarmentTemplateEngine("mvp_tshirt_v1.dxf")
    engine.create_tshirt_block(final_params)