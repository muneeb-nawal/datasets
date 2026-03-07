#!/usr/bin/env python3
"""
Utility to display details of connected BigQuery (BQ) data sources.

Usage:
    python bq_sources.py                        # Show all sources
    python bq_sources.py --source bq-source-001 # Show a specific source
    python bq_sources.py --list                 # List source IDs and names
    python bq_sources.py --table breast_cancer  # Find a specific table
    python bq_sources.py --format json          # Output as JSON
"""

import json
import argparse
import sys
from pathlib import Path


BQ_SOURCES_FILE = Path(__file__).parent / "bq_sources.json"


def load_bq_sources():
    """Load BQ sources metadata from the JSON configuration file."""
    if not BQ_SOURCES_FILE.exists():
        print(f"Error: {BQ_SOURCES_FILE} not found.", file=sys.stderr)
        sys.exit(1)
    with open(BQ_SOURCES_FILE) as f:
        return json.load(f)


def format_table_details(table, indent=4):
    """Format a single table's details for display."""
    pad = " " * indent
    lines = [
        f"{pad}Table:       {table['table_id']}",
        f"{pad}Description: {table.get('description', 'N/A')}",
        f"{pad}Rows:        {table.get('rows', 'N/A'):,}" if isinstance(table.get('rows'), int) else f"{pad}Rows:        {table.get('rows', 'N/A')}",
        f"{pad}Columns:     {table.get('columns', 'N/A')}",
        f"{pad}Local File:  {table.get('local_file', 'N/A')}",
        f"{pad}Modified:    {table.get('last_modified', 'N/A')}",
    ]
    if table.get('labels'):
        labels_str = ", ".join(f"{k}={v}" for k, v in table['labels'].items())
        lines.append(f"{pad}Labels:      {labels_str}")
    if table.get('schema'):
        schema_preview = ", ".join(
            f"{col['name']} ({col['type']})" for col in table['schema'][:4]
        )
        if len(table['schema']) > 4:
            schema_preview += f", ... (+{len(table['schema']) - 4} more)"
        lines.append(f"{pad}Schema:      {schema_preview}")
    return "\n".join(lines)


def format_source_details(source, verbose=False):
    """Format a BQ source's full details for display."""
    conn = source.get('connection', {})
    lines = [
        "=" * 60,
        f"Source ID:   {source['id']}",
        f"Name:        {source['name']}",
        f"Project:     {source['project_id']}",
        f"Dataset:     {source['dataset_id']}",
        f"Description: {source.get('description', 'N/A')}",
        f"Auth Method: {conn.get('auth_method', 'N/A')}",
        f"Location:    {conn.get('location', 'N/A')}",
        f"Tables:      {len(source.get('tables', []))}",
    ]

    tables = source.get('tables', [])
    if tables:
        lines.append("")
        lines.append("  Connected Tables:")
        lines.append("  " + "-" * 40)
        for i, table in enumerate(tables):
            lines.append(format_table_details(table))
            if i < len(tables) - 1:
                lines.append("")

    return "\n".join(lines)


def list_sources(data):
    """Print a summary list of all BQ sources."""
    sources = data.get('bq_sources', [])
    print(f"\nConnected BigQuery Sources ({len(sources)} total)")
    print("=" * 60)
    for source in sources:
        table_count = len(source.get('tables', []))
        print(f"  [{source['id']}] {source['name']}")
        print(f"    Project: {source['project_id']} | Dataset: {source['dataset_id']} | Tables: {table_count}")
        print()


def show_source(data, source_id):
    """Display details for a specific BQ source by ID."""
    sources = data.get('bq_sources', [])
    matched = [s for s in sources if s['id'] == source_id]
    if not matched:
        available = [s['id'] for s in sources]
        print(f"Error: Source '{source_id}' not found.", file=sys.stderr)
        print(f"Available source IDs: {', '.join(available)}", file=sys.stderr)
        sys.exit(1)
    print(f"\nBigQuery Source Details")
    print(format_source_details(matched[0]))
    print("=" * 60)


def show_all_sources(data):
    """Display details for all connected BQ sources."""
    sources = data.get('bq_sources', [])
    total_tables = sum(len(s.get('tables', [])) for s in sources)
    print(f"\nConnected BigQuery Sources")
    print(f"Version: {data.get('version', 'N/A')} | Last Updated: {data.get('last_updated', 'N/A')}")
    print(f"Total Sources: {len(sources)} | Total Tables: {total_tables}")
    for source in sources:
        print()
        print(format_source_details(source))
    print("=" * 60)


def find_table(data, table_id):
    """Find and display details for a specific table across all sources."""
    sources = data.get('bq_sources', [])
    results = []
    for source in sources:
        for table in source.get('tables', []):
            if table['table_id'] == table_id:
                results.append((source, table))

    if not results:
        print(f"Error: Table '{table_id}' not found in any connected BQ source.", file=sys.stderr)
        sys.exit(1)

    for source, table in results:
        print(f"\nTable found in BQ Source: {source['name']}")
        print(f"  Project:  {source['project_id']}")
        print(f"  Dataset:  {source['dataset_id']}")
        print(f"  Full ID:  {source['project_id']}.{source['dataset_id']}.{table['table_id']}")
        print()
        print(format_table_details(table, indent=2))
        print()


def main():
    parser = argparse.ArgumentParser(
        description="Display details of connected BigQuery (BQ) data sources."
    )
    parser.add_argument(
        "--source", metavar="SOURCE_ID",
        help="Show details for a specific BQ source by ID"
    )
    parser.add_argument(
        "--table", metavar="TABLE_ID",
        help="Find and show details for a specific table"
    )
    parser.add_argument(
        "--list", action="store_true",
        help="List all source IDs and names"
    )
    parser.add_argument(
        "--format", choices=["text", "json"], default="text",
        help="Output format (default: text)"
    )

    args = parser.parse_args()
    data = load_bq_sources()

    if args.format == "json":
        if args.source:
            sources = data.get('bq_sources', [])
            matched = [s for s in sources if s['id'] == args.source]
            if not matched:
                print(f"Error: Source '{args.source}' not found.", file=sys.stderr)
                sys.exit(1)
            print(json.dumps(matched[0], indent=2))
        elif args.table:
            sources = data.get('bq_sources', [])
            results = []
            for source in sources:
                for table in source.get('tables', []):
                    if table['table_id'] == args.table:
                        results.append({
                            "source_id": source['id'],
                            "source_name": source['name'],
                            "project_id": source['project_id'],
                            "dataset_id": source['dataset_id'],
                            "table": table
                        })
            if not results:
                print(f"Error: Table '{args.table}' not found.", file=sys.stderr)
                sys.exit(1)
            print(json.dumps(results, indent=2))
        else:
            print(json.dumps(data, indent=2))
        return

    if args.list:
        list_sources(data)
    elif args.source:
        show_source(data, args.source)
    elif args.table:
        find_table(data, args.table)
    else:
        show_all_sources(data)


if __name__ == "__main__":
    main()
