# GDP vs Life Expectancy Analysis

An interactive visualization showing the relationship between GDP per capita and life expectancy across countries over time using Plotly and the Gapminder dataset.

## System Requirements

### Linux (Ubuntu/Debian)
```bash
# Update package list
sudo apt update

# Install Python and pip
sudo apt install python3 python3-pip

# Install virtual environment
sudo apt install python3-venv
```

### macOS
```bash
# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python
brew install python3
```

### Windows
1. Download Python from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Verify installation in Command Prompt:
```cmd
python --version
pip --version
```

## Project Setup

1. Clone the repository:
```bash
git clone <https://github.com/luiz-sachser-devops/animatedScatter-plotly.git>
cd animated_scatter
```

2. Create and activate virtual environment:

**Linux/macOS:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Project Structure
```
animated_scatter/
│
├── GDPxlifeExpct_plot.py     # Main visualization script
└── requirements.txt          # Project dependencies
```

## Running the Project

1. Activate virtual environment:

**Linux/macOS:**
```bash
source venv/bin/activate
```

**Windows:**
```cmd
venv\Scripts\activate
```

2. Run the script:
```bash
python GDPxlifeExpct_plot.py
```

## Features
- Interactive scatter plot visualization
- GDP per capita vs Life Expectancy relationship
- Animation through different years
- Population size represented by bubble size
- Continental categorization by color
- Logarithmic scale for GDP
- Hover information for each country

## Troubleshooting

If you encounter issues:

**Linux/macOS:**
```bash
# Verify Python installation
python3 --version
pip3 --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Windows:**
```cmd
python --version
pip --version
pip install -r requirements.txt --force-reinstall
```
