"""
LLM Trainer for Cotton Leaf Disease Analysis with Expanded Dataset
"""

import json
import os
import torch
from transformers import (
    AutoTokenizer, 
    AutoModelForCausalLM, 
    TrainingArguments, 
    Trainer,
    DataCollatorForLanguageModeling
)
from torch.utils.data import Dataset

class CottonLeafDataset(Dataset):
    """Dataset for cotton leaf disease analysis"""
    
    def __init__(self, data_items, tokenizer, max_length=512):
        self.data = data_items
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.data)
    
    def __getitem__(self, idx):
        item = self.data[idx]
        
        # Format the conversation
        prompt = f"Instruction: {item['instruction']}\nInput: {item['input']}\nOutput: {item['output']}"
        
        # Tokenize
        encoding = self.tokenizer(
            prompt,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten(),
            'labels': encoding['input_ids'].flatten()
        }

class LLMTrainer:
    """
    Trainer for the Cotton Leaf Disease Analysis LLM
    """
    
    def __init__(self, model_name="gpt2"):
        """
        Initialize the LLM trainer
        
        Args:
            model_name (str): Name of the pre-trained model to use
        """
        self.model_name = model_name
        self.output_dir = "./cotton-leaf-llm-advanced"
        
        # Load tokenizer and model
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        
        # Add padding token if it doesn't exist
        if self.tokenizer.pad_token is None:
            self.tokenizer.pad_token = self.tokenizer.eos_token
            self.model.config.pad_token_id = self.model.config.eos_token_id
    
    def prepare_dataset(self):
        """
        Prepare training dataset from existing data and new expanded data
        """
        # Load base training data
        base_data_path = "../llm_leaf_analysis/llm_dataset/train_prompts.json"
        if os.path.exists(base_data_path):
            with open(base_data_path, 'r') as f:
                base_data = json.load(f)
        else:
            base_data = []
        
        # Load expanded dataset from our new additions
        # In a real implementation, this would load from the dataset_expander metadata
        expanded_data = self._generate_expanded_prompts()
        
        # Combine datasets
        combined_data = base_data + expanded_data
        
        # Split into train and validation
        split_idx = int(0.9 * len(combined_data))
        train_data = combined_data[:split_idx]
        val_data = combined_data[split_idx:]
        
        # Create dataset objects
        train_dataset = CottonLeafDataset(train_data, self.tokenizer)
        val_dataset = CottonLeafDataset(val_data, self.tokenizer)
        
        return train_dataset, val_dataset
    
    def _generate_expanded_prompts(self):
        """
        Generate training prompts for newly added data
        In a real implementation, this would read from the actual expanded dataset
        """
        # This is a simplified example - in practice, you would generate these from actual images
        expanded_prompts = [
            {
                "instruction": "Analyze this cotton leaf image for disease symptoms",
                "input": "Image of cotton leaf with bacterial blight symptoms",
                "output": "This cotton leaf shows symptoms of bacterial blight, characterized by water-soaked spots that turn brown and necrotic. Immediate treatment with copper-based bactericides is recommended."
            },
            {
                "instruction": "Provide fertilizer recommendations for this cotton disease",
                "input": "Cotton plant with fusarium wilt",
                "output": "For fusarium wilt, apply Trichoderma harzianum (1 kg per hectare) and calcium nitrate to improve soil health. Ensure good soil drainage to prevent further spread."
            }
        ]
        return expanded_prompts
    
    def train(self):
        """
        Train the LLM with the combined dataset
        """
        print(f"Loading model: {self.model_name}")
        
        # Prepare datasets
        print("Preparing datasets...")
        train_dataset, val_dataset = self.prepare_dataset()
        
        # Training arguments
        training_args = TrainingArguments(
            output_dir=self.output_dir,
            overwrite_output_dir=True,
            num_train_epochs=3,
            per_device_train_batch_size=4,
            per_device_eval_batch_size=4,
            warmup_steps=100,
            logging_steps=50,
            save_steps=500,
            evaluation_strategy="steps",
            eval_steps=500,
            prediction_loss_only=True,
            remove_unused_columns=False,
        )
        
        # Data collator
        data_collator = DataCollatorForLanguageModeling(
            tokenizer=self.tokenizer,
            mlm=False,
        )
        
        # Initialize trainer
        trainer = Trainer(
            model=self.model,
            args=training_args,
            data_collator=data_collator,
            train_dataset=train_dataset,
            eval_dataset=val_dataset,
        )
        
        # Train the model
        print("Starting training...")
        trainer.train()
        
        # Save the model
        print("Saving model...")
        trainer.save_model(self.output_dir)
        self.tokenizer.save_pretrained(self.output_dir)
        
        print(f"Model saved to {self.output_dir}")
        return self.output_dir

def main():
    """Main function to run the training"""
    print("="*60)
    print("TRAINING COTTON LEAF DISEASE ANALYSIS LLM")
    print("="*60)
    
    try:
        # Initialize trainer
        trainer = LLMTrainer()
        
        # Train model
        output_path = trainer.train()
        
        print("\nTraining completed successfully!")
        print(f"Model saved to: {output_path}")
        
    except Exception as e:
        print(f"\nError during training: {e}")
        print("Please ensure you have the required dependencies installed:")
        print("pip install transformers torch")

if __name__ == "__main__":
    main()