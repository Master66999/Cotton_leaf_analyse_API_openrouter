"""
Batch Processor for Cotton Leaf Disease Analysis
"""

import os
import json
import csv
from cotton_disease_analyzer import CottonDiseaseAnalyzer
from PIL import Image
import argparse

def process_batch(input_folder, output_folder):
    """
    Process a batch of cotton leaf images
    
    Args:
        input_folder (str): Path to folder containing cotton leaf images
        output_folder (str): Path to folder where results will be saved
    """
    # Create output folder if it doesn't exist
    os.makedirs(output_folder, exist_ok=True)
    
    # Initialize analyzer
    analyzer = CottonDiseaseAnalyzer()
    
    # Supported image extensions
    image_extensions = {'.jpg', '.jpeg', '.png', '.gif'}
    
    # Get all image files in input folder
    image_files = [
        f for f in os.listdir(input_folder) 
        if os.path.isfile(os.path.join(input_folder, f)) 
        and os.path.splitext(f)[1].lower() in image_extensions
    ]
    
    if not image_files:
        print(f"No image files found in {input_folder}")
        return
    
    print(f"Found {len(image_files)} image files to process")
    
    # Process each image
    results = []
    for i, filename in enumerate(image_files, 1):
        print(f"Processing {i}/{len(image_files)}: {filename}")
        
        try:
            # Full path to image
            image_path = os.path.join(input_folder, filename)
            
            # Analyze image
            result = analyzer.analyze_image(image_path)
            
            # Add filename to result
            result['filename'] = filename
            
            # Save individual result as JSON
            json_output_path = os.path.join(output_folder, f"{os.path.splitext(filename)[0]}_analysis.json")
            with open(json_output_path, 'w') as f:
                json.dump(result, f, indent=2)
            
            # Add to batch results
            results.append(result)
            
            print(f"  ✓ Processed successfully - Predicted: {result.get('predicted_class', 'Unknown')}")
            
        except Exception as e:
            print(f"  ✗ Error processing {filename}: {str(e)}")
            results.append({
                'filename': filename,
                'success': False,
                'error': str(e)
            })
    
    # Save batch results as JSON
    batch_json_path = os.path.join(output_folder, "batch_results.json")
    with open(batch_json_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    # Save batch results as CSV
    batch_csv_path = os.path.join(output_folder, "batch_results.csv")
    if results:
        # Get all possible keys for CSV headers
        all_keys = set()
        for result in results:
            all_keys.update(result.keys())
        
        # Remove nested dictionaries for CSV (they won't serialize properly)
        csv_results = []
        for result in results:
            csv_result = {}
            for key, value in result.items():
                if isinstance(value, (str, int, float, bool)) or value is None:
                    csv_result[key] = value
                elif isinstance(value, list):
                    csv_result[key] = '; '.join(map(str, value))
                else:
                    # Skip complex nested objects for CSV
                    pass
            csv_results.append(csv_result)
        
        # Write CSV
        if csv_results:
            with open(batch_csv_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=csv_results[0].keys())
                writer.writeheader()
                writer.writerows(csv_results)
    
    print(f"\nBatch processing complete!")
    print(f"Results saved to: {output_folder}")
    print(f"JSON results: {batch_json_path}")
    print(f"CSV results: {batch_csv_path}")
    
    # Print summary
    successful = sum(1 for r in results if r.get('success', False))
    print(f"\nSummary:")
    print(f"  Total images: {len(results)}")
    print(f"  Successful: {successful}")
    print(f"  Errors: {len(results) - successful}")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Batch process cotton leaf images for disease analysis')
    parser.add_argument('input_folder', help='Path to folder containing cotton leaf images')
    parser.add_argument('output_folder', help='Path to folder where results will be saved')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.input_folder):
        print(f"Error: Input folder '{args.input_folder}' does not exist")
        return
    
    process_batch(args.input_folder, args.output_folder)

if __name__ == "__main__":
    # Example usage (uncomment to use):
    # process_batch("sample_images", "batch_results")
    
    main()