# CLAUDE.md - Multimodal AI Taxonomy Project

## Project Overview

This is an open-source taxonomy project that maps the complex landscape of multimodal AI model capabilities. The goal is to create a comprehensive, navigable reference for understanding which input modalities can produce which output modalities across different AI platforms.

## Problem Statement

Current AI platforms (Replicate, FAL AI, etc.) lack adequate filtering for multimodal characteristics:
- 20+ models in a single category (e.g., image-to-video) with vastly different capabilities
- Key distinctions often hidden: audio generation, lip sync, reference audio input, etc.
- Users cannot easily filter for specific modality combinations needed for their use cases

## Core Use Cases

### Use Case 1: Lip Sync Video from Prompt
Filter requirement: Image-to-video models that generate lip-synced video with audio from text prompt

### Use Case 2: Ambient Scene Generation
Example: Still image → video with ambient background audio (marketplace sounds, conversations)
Filter requirement: Specific audio generation capabilities beyond simple video generation

## Project Structure

### Primary Deliverable
A folder-based JSON taxonomy that:
1. Enumerates all multimodal AI permutations
2. Organizes them by output modality (video, audio, image, text, 3D)
3. Separates creation vs editing operations
4. Provides extensible metadata for filtering and discovery
5. Follows a common schema for consistency

### Folder Organization
```
taxonomy/
├── schema.json                    # Common schema for all modality files
├── video-generation/
│   ├── creation/                  # Creating video from scratch
│   │   └── modalities.json
│   └── editing/                   # Transforming existing video
│       └── modalities.json
├── audio-generation/
│   ├── creation/
│   └── editing/
├── image-generation/
│   ├── creation/
│   └── editing/
├── text-generation/
│   ├── creation/
│   └── editing/
└── 3d-generation/
    ├── creation/
    └── editing/
```

**Key Principles:**
- Files organized by OUTPUT modality (what is being generated)
- Multimodal inputs (e.g., image + audio → video) go in output modality folder
- Each modalities.json contains an array of related modality objects
- All modality objects follow the schema defined in taxonomy/schema.json

### Key Taxonomy Elements

**Main Modality Categories** (Examples):
- Still image → video (no audio)
- Still image → video (with audio, no lip sync)
- Still image → video (with lip sync)

**Sub-Modality Variations** (Examples):
- Still image → video with lip sync (reference image)
- Still image → video with lip sync (reference character in video)
- Still image → video with audio (character reference via LoRA)
- Music → music (music inpainting)
- Audio → audio (audio inpainting, where music is a melodic subset)

**Expected Scale**: Hundreds to thousands of permutations

## Metadata Fields (Future)

When working on this project, consider these metadata dimensions:
- **Maturity level**: Stability and establishment of the modality
- **Example workflows**: Common usage patterns
- **Use cases**: Specific applications
- **Available platforms**: Where this modality is supported (FAL, Replicate, etc.)
- **Model examples**: Specific models that implement this modality

## Implementation Philosophy

1. **Start with baseline**: Create core JSON structure first
2. **Experiment with hierarchy**: Try multiple organizational approaches
3. **Maintain extensibility**: Design for easy addition of new modalities
4. **Support multiple views**: Same data, different organizations for different needs
5. **Evolving field**: Accommodate new modalities as they emerge

## Working on This Project

### Adding New Modalities

When adding new modalities to the taxonomy:

1. **Determine output modality**: What is being generated? (video, audio, image, text, 3D)
2. **Determine operation type**: Is this creation (generating new) or editing (transforming existing)?
3. **Navigate to folder**: Go to `taxonomy/{output-modality}/{operation-type}/modalities.json`
4. **Follow schema**: Add the new modality object following `taxonomy/schema.json`
5. **Be specific**: Capture subtle distinctions (audio vs. no audio, lip sync vs. ambient, etc.)

### Example: Adding a New Modality

To add "Text to Video with Lip Sync Avatar":

```bash
# Edit: taxonomy/video-generation/creation/modalities.json
# Add to the modalities array:
{
  "id": "text-to-vid-avatar-lipsync",
  "name": "Text to Video (Avatar with Lip Sync)",
  "input": {
    "primary": "text",
    "secondary": []
  },
  "output": {
    "primary": "video",
    "audio": true,
    "audioType": "speech"
  },
  "characteristics": {
    "processType": "synthesis",
    "audioGeneration": "text-to-speech",
    "lipSync": true,
    "lipSyncMethod": "generated-from-text",
    "motionType": "facial"
  },
  "metadata": {
    "maturityLevel": "emerging",
    "commonUseCases": [
      "AI presenter videos",
      "Automated content creation",
      "Virtual spokespersons"
    ],
    "platforms": ["Synthesia", "HeyGen", "D-ID"],
    "exampleModels": []
  }
}
```

### Guidelines for AI Agents

1. **Follow the schema**: All modality objects must conform to `taxonomy/schema.json`
2. **Organized by output**: Files are organized by what's being GENERATED, not the input
3. **Distinction matters**: Subtle differences (audio vs. no audio, lip sync vs. ambient) are critical
4. **Filterable design**: Structure enables querying for specific modality combinations
5. **Open source mindset**: Design for community contributions and clarity
6. **Use query_taxonomy.py**: Test that your additions can be queried correctly

## Key Distinctions to Track

- **Input modalities**: Image, video, audio, music, text, etc.
- **Output modalities**: Same categories, but consider combinations
- **Enhancement characteristics**:
  - Audio presence/absence
  - Audio type (ambient, lip-synced, music, effects)
  - Reference methods (image, LoRA, character in video)
  - Special capabilities (inpainting, style transfer, etc.)

## Documentation Standards

- Keep taxonomy documentation clear and accessible
- Document the organizational logic
- Provide examples for each modality category
- Explain the hierarchy rationale

## Version Control

This is a GitHub project intended as an open-source reference. Maintain:
- Clean commit messages
- Logical versioning of taxonomy iterations
- Documentation of structural changes
- Examples of how to use/query the taxonomy

## Testing Taxonomy Usefulness

When developing or modifying the taxonomy, validate against the core use cases:
1. Can users filter for "still image → lip-synced video from text prompt"?
2. Can users find "image → video with ambient audio generation"?
3. Is it clear how modalities differ from each other?
4. Can new modalities be easily added without restructuring?

## Success Criteria

The taxonomy is successful when:
- All known multimodal permutations are enumerated
- Users can filter/search for specific modality combinations
- The structure is logical and navigable
- New modalities can be added without breaking the organization
- Multiple views of the data serve different use cases
