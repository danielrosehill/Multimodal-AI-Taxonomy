# Multimodal AI Taxonomy Project

## Context

There has been rapid development in multimodal AI recently, with platforms like Replicate and FAL AI offering numerous models. The challenge is navigating the vast diversity and permutations of multimodal AI - specifically, understanding what input modalities can produce what output modalities.

## The Problem

Current platforms don't provide adequate filtering for multimodal characteristics:

- **Example**: 20+ different models in FAL's image-to-video series
- These models differ not just in resolution, parameters, and max duration, but also in **modality support**
- **Key distinction**: Some image-to-video models generate video without audio, while others generate video with audio
- **Further complexity**: How is audio generated?
  - Text-to-audio prompting?
  - Reference audio input?
  - Lip sync capabilities?

## Use Cases

### Use Case 1: Lip Sync Video from Prompt
Filter for: Image-to-video models that can generate lip-synced video with audio from a text prompt

### Use Case 2: Ambient Scene Generation
Example: Still image of a crowded Jerusalem marketplace
- Desired output: Video with ambient background audio (conversation noise, vendors calling out prices)
- This requires filtering for specific audio generation capabilities

## Project Objective

Create a comprehensive taxonomy of multimodal AI permutations to:
1. Serve as a personal reference
2. Function as an open-source project
3. Enable better navigation and filtering of multimodal AI models

## Taxonomy Structure

### Example Modalities (Main Categories)
- Still image → video (no audio)
- Still image → video (with audio, no lip sync)
- Still image → video (with lip sync)

### Example Sub-Modalities
- Still image → video with lip sync (reference image)
- Still image → video with lip sync (reference character in video)
- Still image → video with audio (character reference via LoRA)
- Music → music (music inpainting)
- Audio → audio (audio inpainting)
  - Note: Music inpainting is a subset of audio inpainting (melodic vs. general audio)

### Potential Scale
Enumerating all modalities could yield **hundreds or thousands** of different permutations.

## Task Definition

### Primary Task
Create a JSON-based taxonomy that:
1. Enumerates and lists all multimodal AI permutations
2. Organizes them in a hierarchical structure
3. Provides a logical taxonomy representation

### Implementation Approach
1. Create a baseline JSON structure
2. Explore various ways of mapping the hierarchy
3. Experiment with different organizational approaches by manipulating the JSON

### Future Metadata Fields
Consider including:
- **Maturity level**: How established/stable is this modality?
- **Example workflows**: Common use cases
- **Use cases**: Specific applications
- **Available platforms**: Where this modality is supported
- **Model examples**: Specific models that support this modality

## Deliverables

1. Initial baseline JSON taxonomy
2. Documentation of the organizational structure
3. Extensible format for adding new modalities as they emerge
4. Multiple views/organizations of the same data for different use cases

## Notes

This is an evolving field, so the taxonomy should be designed to accommodate:
- New modalities as they emerge
- Refinement of existing categories
- Multiple ways of viewing/filtering the same data
- Community contributions (open source)