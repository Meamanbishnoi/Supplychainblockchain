# Supply Chain Blockchain Tracker

## Overview
This is a Python project that implements a simple blockchain to track products in a supply chain.  
It allows a product to move from **Manufacturer → Distributor → Retailer → Customer**, and each stage is recorded as a block in the blockchain.  
The blockchain ensures that product data is secure and tamper-proof.

## Features
- Add products from Manufacturer
- Update product status at Distributor and Retailer
- Record delivery to Customer
- Display the full blockchain with product details
- Command-Line Interface (CLI) for easy interaction

## Planned Improvements
- Flask-based Web UI for better interface
- Stage validation to prevent skipping stages
- Duplicate product ID checks
- Testing with larger datasets

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/SupplyChainBlockchain.git
