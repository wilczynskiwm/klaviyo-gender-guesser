# Klaviyo Gender Guesser

A simple Python tool to automatically add gender information (Mr./Mrs.) to Klaviyo subscriber CSV exports based on first names.

## Features

- Automatically detects gender from first names
- Supports both Polish and English names (and many other languages)
- Only updates records where gender can be determined with certainty
- Preserves original CSV structure
- Simple command-line interface

## Use Case

Most subscription forms don't ask users for their gender to keep the signup process simple. This tool enriches your Klaviyo subscriber list by automatically detecting gender from first names, allowing you to personalize your email campaigns with proper salutations (Mr./Mrs.) without asking subscribers for this information directly.

## Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/klaviyo-gender-guesser.git
cd klaviyo-gender-guesser
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic usage (overwrites input file):
```bash
python klaviyo_gender.py subscribers.csv
```

### Save to a different file:
```bash
python klaviyo_gender.py input.csv -o output.csv
```

### Quiet mode (suppress statistics):
```bash
python klaviyo_gender.py subscribers.csv --quiet
```

### Get help:
```bash
python klaviyo_gender.py --help
```

## CSV Format

Your CSV file must contain at least these columns:
- `First Name` - The subscriber's first name
- `Gender` - Will be populated with `Mr.` or `Mrs.`

Example input CSV:
```csv
Email,First Name,Last Name,Gender
anna.kowalska@example.com,Anna,Kowalska,
john.smith@example.com,John,Smith,
```

Example output CSV:
```csv
Email,First Name,Last Name,Gender
anna.kowalska@example.com,Anna,Kowalska,Mrs.
john.smith@example.com,John,Smith,Mr.
```

## How It Works

The tool uses the [gender-guesser](https://pypi.org/project/gender-guesser/) library, which contains a large database of names from various countries and cultures.

**Important**: The tool only updates records where it can determine gender with certainty. Names that are:
- Unknown
- Androgynous
- Ambiguous (mostly_male/mostly_female)

...are skipped to avoid incorrect assignments.

## Example Output

```
==================================================
GENDER UPDATE STATISTICS
==================================================
Total records:           1729
Updated as Mr.:          245
Updated as Mrs.:         1243
Skipped (no name):       91
Skipped (uncertain):     150
--------------------------------------------------
Total updated:           1488 (86.1%)
==================================================

Output saved to: subscribers.csv
```

## Working with Klaviyo

### Export from Klaviyo
1. Log in to your Klaviyo account
2. Go to your list
3. Click "Export List"
4. Download the CSV file

### Process the file
5. Run this tool on the downloaded CSV:
   ```bash
   python klaviyo_gender.py your-export.csv -o updated-export.csv
   ```

### Import back to Klaviyo
6. In Klaviyo, go to your list
7. Click "Import Contacts"
8. Upload the updated CSV file
9. Map the columns (Email, First Name, Last Name, Gender)
10. Choose "Update existing profiles" to merge the gender data with existing contacts
11. Complete the import

This way you'll enrich your existing subscriber list with gender information without creating duplicate contacts.

## Limitations

- Gender detection is based on name databases and may not be 100% accurate
- Only provides binary gender options (Mr./Mrs.)
- Requires first name to be present
- May not recognize very rare or unique names

## License

MIT License - feel free to use and modify as needed.

## Contributing

Issues and pull requests are welcome!
