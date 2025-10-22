# Multimodal AI Taxonomy

A comprehensive, folder-based taxonomy for mapping multimodal AI model capabilities across input and output modalities.

## Structure

The taxonomy is organized by **output modality** with subfolders for **creation** vs **editing** operations:

```
taxonomy/
├── schema.json                          # Common schema definition for all modality files
├── video-generation/
│   ├── creation/
│   │   └── modalities.json             # Creating video from scratch
│   └── editing/
│       └── modalities.json             # Transforming existing video
├── audio-generation/
│   ├── creation/
│   │   └── modalities.json             # Creating audio from scratch
│   └── editing/
│       └── modalities.json             # Transforming existing audio
├── image-generation/
│   ├── creation/
│   │   └── modalities.json             # Creating images from scratch
│   └── editing/
│       └── modalities.json             # Transforming existing images
├── text-generation/
│   ├── creation/
│   │   └── modalities.json             # Creating text from scratch (future)
│   └── editing/
│       └── modalities.json             # Transforming existing text (future)
└── 3d-generation/
    ├── creation/
    │   └── modalities.json             # Creating 3D models
    └── editing/
        └── modalities.json             # Transforming 3D models (future)
```

## Organizational Principles

### 1. Output Modality Organization
- Folders are organized by **what is being generated/produced**
- Example: "Image to Video" lives in `video-generation/` because video is the output

### 2. Creation vs Editing
- **Creation**: Generating new content from scratch (text-to-video, image-to-video, etc.)
- **Editing**: Modifying existing content (video-to-video, audio-to-audio, image-to-image)

### 3. Multimodal Inputs
- When multiple inputs are used (e.g., image + audio → video), file placement is determined by the **output** modality
- Example: "Image + Audio to Video" goes in `video-generation/creation/`

## Schema Definition

All modality JSON files follow a common schema defined in `schema.json`. Each file contains:

```json
{
  "fileType": "multimodal-ai-taxonomy",
  "outputModality": "video|audio|image|text|3d-model",
  "operationType": "creation|editing",
  "description": "Human-readable description",
  "modalities": [
    // Array of modality objects
  ]
}
```

### Modality Object Structure

Each modality in the array follows this pattern:

```json
{
  "id": "unique-kebab-case-id",
  "name": "Human Readable Name",
  "input": {
    "primary": "main-input-type",
    "secondary": ["additional", "input", "types"]
  },
  "output": {
    "primary": "output-type",
    "audio": true|false,
    "audioType": "speech|music|ambient|etc"
  },
  "characteristics": {
    // Flexible object with modality-specific characteristics
    // See schema.json for available fields
  },
  "metadata": {
    "maturityLevel": "experimental|emerging|mature",
    "commonUseCases": ["use case 1", "use case 2"],
    "platforms": ["Platform 1", "Platform 2"],
    "exampleModels": ["Model 1", "Model 2"]
  },
  "relationships": {
    // Optional: parent/child/related modality IDs
  }
}
```

## For AI Agents

When working with this taxonomy:

### Adding New Modalities

1. Determine the **output modality** (video, audio, image, text, 3d-model)
2. Determine if it's **creation** (generating new) or **editing** (transforming existing)
3. Navigate to the appropriate folder (e.g., `video-generation/creation/`)
4. Add the new modality object to the `modalities` array in `modalities.json`
5. Follow the schema defined in `schema.json`

### Example: Adding "Text to Audio with Emotion Control"

This generates audio (output) from scratch (creation):

```bash
# Edit: audio-generation/creation/modalities.json
# Add to the modalities array:
{
  "id": "text-to-audio-emotion-control",
  "name": "Text to Audio (Emotion Control)",
  "input": {
    "primary": "text",
    "secondary": []
  },
  "output": {
    "primary": "audio",
    "audioType": "speech"
  },
  "characteristics": {
    "processType": "synthesis",
    "audioType": "speech",
    "voiceCloning": false,
    "emotionControl": true
  },
  "metadata": {
    "maturityLevel": "emerging",
    "commonUseCases": [
      "Emotional narration",
      "Character voice acting",
      "Interactive storytelling"
    ],
    "platforms": ["ElevenLabs", "Experimental"],
    "exampleModels": []
  }
}
```

### Creating New Modality Categories

If you need to add a new output modality type (e.g., `haptic-generation`):

1. Create the folder structure:
   ```bash
   mkdir -p taxonomy/haptic-generation/{creation,editing}
   ```

2. Create `modalities.json` files in both subfolders:
   ```json
   {
     "fileType": "multimodal-ai-taxonomy",
     "outputModality": "haptic",
     "operationType": "creation",
     "description": "Modalities for creating haptic feedback from various inputs",
     "modalities": []
   }
   ```

3. Update `schema.json` to include "haptic" in the output modality enum

### Querying the Taxonomy

To find modalities matching specific criteria:

1. **By output type**: Navigate to the appropriate folder (e.g., `video-generation/`)
2. **By operation**: Look in `creation/` or `editing/` subfolder
3. **By characteristics**: Parse JSON and filter by characteristics fields
   - Lip sync: `characteristics.lipSync === true`
   - Audio generation: `output.audio === true`
   - Maturity: `metadata.maturityLevel === "mature"`

### Filtering Examples

**Use Case 1**: Find all ways to generate video with lip sync from text
```
Folder: video-generation/creation/
Filter: characteristics.lipSync === true
        AND characteristics.audioPrompting === "text-based"
Results: img-to-vid-lipsync-text, img-to-vid-lipsync-lora
```

**Use Case 2**: Find mature image generation methods
```
Folder: image-generation/creation/
Filter: metadata.maturityLevel === "mature"
Results: text-to-img
```

**Use Case 3**: Find all audio editing capabilities
```
Folder: audio-generation/editing/
Filter: All modalities in this folder
Results: audio-to-audio-inpainting, music-to-music-inpainting
```

## Key Characteristics Fields

Different modality types use different characteristics fields. Common ones include:

- **processType**: synthesis, transformation, inpainting, editing, enhancement, rendering
- **audioGeneration**: none, synthesized, text-to-speech, reference-based
- **lipSync**: true/false
- **motionType**: general, facial, audio-driven, audio-reactive, guided, camera-path
- **transformationTypes**: array of transformation types for editing operations
- **maturityLevel**: experimental, emerging, mature

See `schema.json` for the complete list of available fields and their allowed values.

## Extending the Schema

As new modality types emerge:

1. Add new enum values to appropriate fields in `schema.json`
2. Add new characteristics properties as needed
3. Document the new fields in the schema's property descriptions
4. Update this README with examples

## Validation

To validate that a modality file follows the schema:

```bash
# Using a JSON schema validator
npm install -g ajv-cli
ajv validate -s taxonomy/schema.json -d taxonomy/video-generation/creation/modalities.json
```

## Migration from Original Structure

The original `taxonomy.json` file has been migrated to this folder-based structure:

- Single flat array → Organized by output modality and operation type
- Categories metadata → Implicit in folder structure
- All modality objects → Distributed across appropriate modality files
- Schema enforcement → Explicit schema.json for validation

## Benefits of This Structure

1. **Scalability**: Easy to add new modalities without file bloat
2. **Organization**: Clear categorization by output and operation type
3. **Discoverability**: Navigate folder structure to find relevant modalities
4. **Maintainability**: Each file focuses on a specific domain
5. **Agent-friendly**: Clear patterns for AI agents to follow when adding/querying
6. **Extensible**: Easy to add new modality types as folders
7. **Schema-enforced**: Common pattern ensures consistency
