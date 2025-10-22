#!/usr/bin/env python3

"""
Query the Multimodal AI Taxonomy

This script demonstrates how to filter and query the folder-based taxonomy
for specific modality combinations.
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Any


def load_taxonomy() -> List[Dict[str, Any]]:
    """Load all modalities from the folder-based taxonomy structure."""
    all_modalities = []
    taxonomy_dir = Path('taxonomy')

    # Iterate through all modality folders
    for modality_folder in taxonomy_dir.iterdir():
        if not modality_folder.is_dir():
            continue

        # Iterate through creation/editing subfolders
        for operation_folder in modality_folder.iterdir():
            if not operation_folder.is_dir():
                continue

            # Load modalities.json from each folder
            modalities_file = operation_folder / 'modalities.json'
            if modalities_file.exists():
                with open(modalities_file, 'r') as f:
                    data = json.load(f)
                    # Add folder context to each modality
                    for modality in data.get('modalities', []):
                        modality['_folder'] = str(modality_folder.name)
                        modality['_operation'] = str(operation_folder.name)
                        all_modalities.append(modality)

    return all_modalities


def filter_modalities(
    modalities: List[Dict[str, Any]],
    **filters
) -> List[Dict[str, Any]]:
    """
    Filter modalities based on criteria.

    Examples:
        filter_modalities(modalities, folder='video-generation')
        filter_modalities(modalities, operation='creation')
        filter_modalities(modalities, output_audio=True)
        filter_modalities(modalities, maturity_level='mature')
    """
    results = modalities

    for key, value in filters.items():
        # Handle folder/operation filters
        if key == 'folder':
            results = [m for m in results if m.get('_folder') == value]
        elif key == 'operation':
            results = [m for m in results if m.get('_operation') == value]
        # Handle nested keys with underscore notation
        elif key == 'output_audio':
            results = [m for m in results if m['output'].get('audio') == value]
        elif key == 'output_audio_type':
            results = [m for m in results if m['output'].get('audioType') == value]
        elif key == 'maturity_level':
            results = [m for m in results if m['metadata'].get('maturityLevel') == value]
        elif key == 'lip_sync':
            results = [m for m in results if m['characteristics'].get('lipSync') == value]
        elif key.startswith('char_'):
            # Characteristics filters
            char_key = key[5:]  # Remove 'char_' prefix
            results = [m for m in results if m['characteristics'].get(char_key) == value]
        else:
            # Direct top-level filters
            results = [m for m in results if m.get(key) == value]

    return results


def print_modality_summary(modality: Dict[str, Any]) -> None:
    """Print a formatted summary of a modality."""
    print(f"\n  ✓ {modality['name']} ({modality['id']})")
    print(f"    Folder: {modality['_folder']} / {modality['_operation']}")
    print(f"    Input: {modality['input']['primary']}", end='')
    if modality['input']['secondary']:
        print(f" + {', '.join(modality['input']['secondary'])}")
    else:
        print()
    print(f"    Output: {modality['output']['primary']}", end='')
    if modality['output'].get('audio'):
        print(f" (with {modality['output'].get('audioType', 'audio')})")
    else:
        print()
    print(f"    Maturity: {modality['metadata']['maturityLevel']}")

    if modality['metadata'].get('platforms'):
        print(f"    Platforms: {', '.join(modality['metadata']['platforms'])}")

    if modality['metadata'].get('exampleModels'):
        print(f"    Models: {', '.join(modality['metadata']['exampleModels'])}")


def main():
    """Run example queries against the taxonomy."""
    modalities = load_taxonomy()

    print("="*70)
    print("Multimodal AI Taxonomy - Query Examples (Folder-Based)")
    print("="*70)

    # Query 1: Video generation with audio
    print("\nQuery 1: All video generation modalities with audio")
    print("-"*70)
    results = filter_modalities(
        modalities,
        folder='video-generation',
        output_audio=True
    )
    print(f"Found {len(results)} modalities:")
    for m in results:
        print_modality_summary(m)

    # Query 2: Lip sync capabilities
    print("\n" + "="*70)
    print("\nQuery 2: All modalities with lip sync")
    print("-"*70)
    results = filter_modalities(modalities, lip_sync=True)
    print(f"Found {len(results)} modalities:")
    for m in results:
        print_modality_summary(m)

    # Query 3: Mature modalities only
    print("\n" + "="*70)
    print("\nQuery 3: Mature (well-established) modalities")
    print("-"*70)
    results = filter_modalities(modalities, maturity_level='mature')
    print(f"Found {len(results)} modalities:")
    for m in results:
        print_modality_summary(m)

    # Query 4: Audio creation
    print("\n" + "="*70)
    print("\nQuery 4: Audio creation modalities")
    print("-"*70)
    results = filter_modalities(
        modalities,
        folder='audio-generation',
        operation='creation'
    )
    print(f"Found {len(results)} modalities:")
    for m in results:
        print_modality_summary(m)

    # Query 5: Ambient audio generation
    print("\n" + "="*70)
    print("\nQuery 5: Ambient audio generation")
    print("-"*70)
    results = filter_modalities(modalities, output_audio_type='ambient')
    print(f"Found {len(results)} modalities:")
    for m in results:
        print_modality_summary(m)

    # Query 6: All editing operations
    print("\n" + "="*70)
    print("\nQuery 6: All editing operations")
    print("-"*70)
    results = filter_modalities(modalities, operation='editing')
    print(f"Found {len(results)} modalities:")
    for m in results:
        print_modality_summary(m)

    # Statistics
    print("\n" + "="*70)
    print("\nTaxonomy Statistics")
    print("-"*70)
    print(f"Total modalities: {len(modalities)}")

    # Count by folder
    folder_counts = {}
    for m in modalities:
        folder = m['_folder']
        folder_counts[folder] = folder_counts.get(folder, 0) + 1

    print("\nBy output modality:")
    for folder, count in sorted(folder_counts.items()):
        print(f"  {folder}: {count}")

    # Count by operation
    operation_counts = {}
    for m in modalities:
        operation = m['_operation']
        operation_counts[operation] = operation_counts.get(operation, 0) + 1

    print("\nBy operation type:")
    for operation, count in sorted(operation_counts.items()):
        print(f"  {operation}: {count}")

    # Count by maturity
    maturity_counts = {}
    for m in modalities:
        level = m['metadata']['maturityLevel']
        maturity_counts[level] = maturity_counts.get(level, 0) + 1

    print("\nBy maturity level:")
    for level in ['mature', 'emerging', 'experimental']:
        count = maturity_counts.get(level, 0)
        print(f"  {level}: {count}")

    # Count by audio capability
    with_audio = len([m for m in modalities if m['output'].get('audio')])
    without_audio = len(modalities) - with_audio
    print(f"\nAudio output:")
    print(f"  With audio: {with_audio}")
    print(f"  Without audio: {without_audio}")

    print("\n" + "="*70)


if __name__ == '__main__':
    main()
