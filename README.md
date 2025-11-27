# Advanced Cotton Leaf Disease Analyzer

This is an enhanced version of the cotton leaf disease analysis web application with advanced features including shadow removal, dynamic dataset expansion, and improved UI.

## Features

### 1. Shadow Removal Preprocessing
- Advanced image preprocessing using illumination correction
- Retinex algorithm implementation for better shadow removal
- Enhanced image quality for more accurate disease detection

### 2. Dynamic Dataset Expansion
- Automatically adds new images to the dataset for continuous learning
- Maintains metadata and statistics for dataset management
- Supports train/validation/test splits for new data

### 3. Advanced Dashboard
- Comprehensive analytics and visualization
- Disease distribution charts
- Dataset statistics and recent analyses tracking

### 4. Fertilizer Recommendation System
- Disease-specific fertilizer recommendations
- Application timing and quantity guidance
- Precautions and best practices

### 5. Crop Identification
- Automatic crop type identification
- Growth stage information
- Optimal conditions guidance

### 6. LLM Training Pipeline
- Integrated training pipeline for continuous model improvement
- Combines existing dataset with newly added images
- Automatic prompt generation for new data

## Installation

1. Clone the repository
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## OpenRouter API Configuration

The application now supports OpenRouter API keys for accessing various LLMs:

1. Get your OpenRouter API key from https://openrouter.ai/keys
2. Add it to the `.env` file:
   ```
   OPENAI_API_KEY=sk-or-v1-your-api-key-here
   ```

The application will automatically work with OpenRouter without any code changes.

## Usage

1. Start the web application:
   ```
   python app.py
   ```

2. Access the application in your browser at `http://localhost:5000`

3. Upload a cotton leaf image for analysis

4. View detailed results including disease diagnosis, fertilizer recommendations, and crop information

5. Access the dashboard at `http://localhost:5000/dashboard` for analytics

## API Endpoints

- `POST /upload` - Upload and analyze an image
- `POST /api/analyze` - API endpoint for image analysis
- `GET /dashboard` - Advanced analytics dashboard
- `GET /api/dataset-stats` - Dataset statistics API

## Modules

- `app.py` - Main Flask application
- `cotton_disease_analyzer.py` - Core analysis logic
- `shadow_removal.py` - Shadow removal preprocessing
- `dataset_expander.py` - Dataset expansion functionality
- `fertilizer_recommender.py` - Fertilizer recommendation system
- `crop_identifier.py` - Crop identification module
- `llm_trainer.py` - LLM training pipeline

## Technologies Used

- Flask (Web Framework)
- PyTorch (Machine Learning)
- OpenCV (Image Processing)
- Transformers (LLM)
- Bootstrap (Frontend Framework)
- Chart.js (Data Visualization)

## License

This project is licensed under the MIT License.