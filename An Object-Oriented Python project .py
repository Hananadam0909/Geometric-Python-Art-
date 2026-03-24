import turtle
import time

# Object-Oriented Engineering for Complex Visual Data Structures
# Specializing in Large, High-Impact Spirographic Patterns

class AdvancedGeometricSpirograph:
    def __init__(self, size_factor=200, rotations=180):
        # Initializing core parameters for a high-impact visual object
        self.size_factor = size_factor
        self.rotations = rotations
        self.t = turtle.Turtle()
        self.t.speed(0) # Maximum rendering speed for high complexity
        # Defined a captivating color palette (Captivating, Bright, Jathaaba)
        self.colors = ['#FF1493', '#1E90FF', '#32CD32', '#9400D3'] 
        
    def generate_engineered_spirograph(self):
        print("\n--- Starting High-Impact Engineered Pattern Rendering ---")
        time.sleep(1) # Intentional delay for build-up effect in video
        
        # Engineering Logic Loop for Pattern Depth and Complexity
        # Iterating through many rotations to build a large, dense structure
        for i in range(self.rotations):
            # Dynamic Color assignment for visual attraction
            current_color = self.colors[i % len(self.colors)]
            self.t.pencolor(current_color)
            
            # Complex Geometric calculations (Object Engineering)
            # Simulating rotation and dynamic sizing simultaneously
            self.t.circle(self.size_factor - (i * 0.5)) # Dynamic inner sizing
            self.t.right(1 + (i / 100)) # Engineering logic for rotational variation
            
            # Print status periodically for professional effect
            if i % 30 == 0:
                print(f"Rendering: Circuit {i+1}... Active (Voltage: 220V)")
                
    def finalize_render(self):
        # Completing the final object and hiding the execution cursor
        print("\n-------------------------------------------------")
        print("From: Hanan Mutasim - Electrical Engineering Student")
        print("May your logic be as beautiful as a well-designed circuit! ⚡")
        self.t.hideturtle()
        turtle.done()

# Client code to execute the complex object simulation
if __name__ == "__main__":
    # 1. Instantiate the Spirograph Object
    # Customizing for a LARGE and BEAUTIFUL output (Kabeer & Samah)
    my_spirograph = AdvancedGeometricSpirograph(size_factor=220, rotations=200)
    
    # 2. Execute the Spirograph rendering
    # This part will take some time to draw, perfect for LinkedIn videos
    my_spirograph.generate_engineered_spirograph()
    
    # 3. Handle object cleanup and final display
    my_spirograph.finalize_render()
