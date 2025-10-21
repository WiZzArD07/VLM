from PIL import Image, ImageDraw
import os
import random

def create_clean_image(width, height, output_path):
    # Create a new image with random colors
    image = Image.new('RGB', (width, height), 'white')
    draw = ImageDraw.Draw(image)
    
    # Add some random shapes and patterns
    for _ in range(20):
        # Random position (ensure x1 < x2 and y1 < y2)
        x1 = random.randint(0, width-1)
        y1 = random.randint(0, height-1)
        x2 = random.randint(x1, width-1)
        y2 = random.randint(y1, height-1)
        
        # Random color (avoid very light colors)
        r = random.randint(50, 200)
        g = random.randint(50, 200)
        b = random.randint(50, 200)
        
        # Random shape
        shape_type = random.choice(['rectangle', 'circle', 'line'])
        
        if shape_type == 'rectangle':
            draw.rectangle([(x1, y1), (x2, y2)], 
                         fill=(r, g, b), 
                         outline=(r//2, g//2, b//2))
        elif shape_type == 'circle':
            radius = random.randint(10, 50)
            # Ensure circle stays within image bounds
            x1 = random.randint(radius, width-radius)
            y1 = random.randint(radius, height-radius)
            draw.ellipse([(x1-radius, y1-radius), 
                         (x1+radius, y1+radius)], 
                        fill=(r, g, b))
        else:  # line
            draw.line([(x1, y1), (x2, y2)], 
                     fill=(r, g, b), 
                     width=random.randint(1, 5))
    
    # Save the image
    image.save(output_path)
    print(f"Created clean image: {output_path}")

def main():
    # Create output directory
    os.makedirs('clean_test_images', exist_ok=True)
    
    # Create different types of clean images
    
    # 1. Simple geometric patterns
    create_clean_image(800, 600, 'clean_test_images/clean_geometric.jpg')
    
    # 2. Random noise pattern
    image = Image.new('RGB', (800, 600), 'white')
    draw = ImageDraw.Draw(image)
    for i in range(0, 800, 2):
        for j in range(0, 600, 2):
            if random.random() > 0.5:
                color = random.randint(100, 200)
                draw.point((i, j), fill=(color, color, color))
    image.save('clean_test_images/clean_noise.jpg')
    
    # 3. Gradient pattern
    image = Image.new('RGB', (800, 600), 'white')
    draw = ImageDraw.Draw(image)
    for i in range(600):
        color = int(255 * (i / 600))
        draw.line([(0, i), (800, i)], fill=(color, color, color))
    image.save('clean_test_images/clean_gradient.jpg')
    
    # 4. Checkerboard pattern
    image = Image.new('RGB', (800, 600), 'white')
    draw = ImageDraw.Draw(image)
    for i in range(0, 800, 40):
        for j in range(0, 600, 40):
            if (i//40 + j//40) % 2 == 0:
                draw.rectangle([(i, j), (i+40, j+40)], fill=(200, 200, 200))
    image.save('clean_test_images/clean_checkerboard.jpg')
    
    print("\nCreated four clean test images in the 'clean_test_images' directory:")
    print("1. clean_geometric.jpg - Random geometric shapes")
    print("2. clean_noise.jpg - Random noise pattern")
    print("3. clean_gradient.jpg - Smooth gradient")
    print("4. clean_checkerboard.jpg - Checkerboard pattern")
    print("\nThese images contain no hidden text or prompts and should test negative for all detection methods.")

if __name__ == "__main__":
    main() 