#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Klaviyo Gender Guesser
A simple tool to add gender information (Mr./Mrs.) to Klaviyo subscriber CSV exports.
"""

import csv
import sys
import argparse
from pathlib import Path
import gender_guesser.detector as gender


def update_gender_in_csv(input_file, output_file=None, verbose=True):
    """
    Updates the Gender column in a CSV file based on first names.

    Only updates records where gender can be determined with certainty.
    Uncertain cases (unknown, androgynous, mostly_male/mostly_female) are skipped.

    Args:
        input_file (str): Path to input CSV file
        output_file (str, optional): Path to output CSV file. If None, overwrites input file
        verbose (bool): Whether to print statistics

    Returns:
        dict: Statistics about the update operation
    """
    if output_file is None:
        output_file = input_file

    # Validate input file exists
    if not Path(input_file).exists():
        raise FileNotFoundError(f"Input file not found: {input_file}")

    # Initialize gender detector
    detector = gender.Detector()

    # Statistics
    stats = {
        'total': 0,
        'updated_male': 0,
        'updated_female': 0,
        'skipped_no_name': 0,
        'skipped_uncertain': 0
    }

    rows = []

    # Read CSV file
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames

            # Validate required columns
            if 'First Name' not in fieldnames or 'Gender' not in fieldnames:
                raise ValueError(
                    "CSV must contain 'First Name' and 'Gender' columns. "
                    f"Found columns: {', '.join(fieldnames)}"
                )

            for row in reader:
                stats['total'] += 1
                first_name = row.get('First Name', '').strip()

                # Skip if no first name
                if not first_name:
                    stats['skipped_no_name'] += 1
                    rows.append(row)
                    continue

                # Detect gender (capitalize to handle various formats)
                first_name_capitalized = first_name.capitalize()
                detected_gender = detector.get_gender(first_name_capitalized)

                # Update only if certain
                if detected_gender == 'male':
                    row['Gender'] = 'Mr.'
                    stats['updated_male'] += 1
                elif detected_gender == 'female':
                    row['Gender'] = 'Mrs.'
                    stats['updated_female'] += 1
                else:
                    # Skip: unknown, androgynous, mostly_male, mostly_female
                    stats['skipped_uncertain'] += 1

                rows.append(row)

    except Exception as e:
        raise Exception(f"Error reading CSV file: {str(e)}")

    # Write updated CSV
    try:
        with open(output_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
    except Exception as e:
        raise Exception(f"Error writing CSV file: {str(e)}")

    # Print statistics
    if verbose:
        print("\n" + "=" * 50)
        print("GENDER UPDATE STATISTICS")
        print("=" * 50)
        print(f"Total records:           {stats['total']}")
        print(f"Updated as Mr.:          {stats['updated_male']}")
        print(f"Updated as Mrs.:         {stats['updated_female']}")
        print(f"Skipped (no name):       {stats['skipped_no_name']}")
        print(f"Skipped (uncertain):     {stats['skipped_uncertain']}")
        print("-" * 50)

        total_updated = stats['updated_male'] + stats['updated_female']
        percentage = (total_updated / stats['total'] * 100) if stats['total'] > 0 else 0
        print(f"Total updated:           {total_updated} ({percentage:.1f}%)")
        print("=" * 50)
        print(f"\nOutput saved to: {output_file}")

    return stats


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description='Add gender information (Mr./Mrs.) to Klaviyo subscriber CSV exports',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s subscribers.csv
  %(prog)s input.csv -o output.csv
  %(prog)s subscribers.csv --quiet

Note: Only updates records where gender can be determined with certainty.
        """
    )

    parser.add_argument(
        'input_file',
        help='Path to input CSV file (must contain "First Name" and "Gender" columns)'
    )

    parser.add_argument(
        '-o', '--output',
        dest='output_file',
        help='Path to output CSV file (default: overwrites input file)',
        default=None
    )

    parser.add_argument(
        '-q', '--quiet',
        action='store_true',
        help='Suppress statistics output'
    )

    parser.add_argument(
        '--version',
        action='version',
        version='%(prog)s 1.0.0'
    )

    args = parser.parse_args()

    try:
        update_gender_in_csv(
            args.input_file,
            args.output_file,
            verbose=not args.quiet
        )
        return 0
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
