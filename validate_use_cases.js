#!/usr/bin/env node

/**
 * Validation script for Multimodal AI Taxonomy
 *
 * This script validates that the taxonomy successfully addresses
 * the two core use cases outlined in the project requirements.
 */

const fs = require('fs');
const path = require('path');

// Load the taxonomy
const taxonomyPath = path.join(__dirname, 'taxonomy.json');
const taxonomy = JSON.parse(fs.readFileSync(taxonomyPath, 'utf8'));
const modalities = taxonomy.taxonomy.modalities;

console.log('='.repeat(70));
console.log('Multimodal AI Taxonomy - Use Case Validation');
console.log('='.repeat(70));
console.log();

/**
 * Use Case 1: Lip Sync Video from Prompt
 * Filter for: Image-to-video models that can generate lip-synced video
 * with audio from a text prompt
 */
console.log('USE CASE 1: Lip Sync Video from Text Prompt');
console.log('-'.repeat(70));
console.log('Requirement: Image-to-video with lip sync from text prompt');
console.log();

const useCaseOne = modalities.filter(m =>
  m.category === 'image-to-video' &&
  m.output.audio === true &&
  m.characteristics.lipSync === true &&
  m.characteristics.audioPrompting === 'text-based'
);

console.log(`Found ${useCaseOne.length} matching modality/modalities:\n`);
useCaseOne.forEach(m => {
  console.log(`  ✓ ${m.name} (${m.id})`);
  console.log(`    Input: ${m.input.primary} + ${m.input.secondary.join(', ')}`);
  console.log(`    Output: ${m.output.primary} with ${m.output.audioType}`);
  console.log(`    Lip Sync Method: ${m.characteristics.lipSyncMethod}`);
  console.log(`    Maturity: ${m.metadata.maturityLevel}`);
  console.log(`    Platforms: ${m.metadata.platforms.join(', ')}`);
  console.log(`    Example Models: ${m.metadata.exampleModels.join(', ') || 'None listed'}`);
  console.log();
});

console.log('Validation: ' + (useCaseOne.length > 0 ? '✓ PASSED' : '✗ FAILED'));
console.log();
console.log('='.repeat(70));
console.log();

/**
 * Use Case 2: Ambient Scene Generation
 * Example: Still image of crowded Jerusalem marketplace
 * Desired output: Video with ambient background audio
 * (conversation noise, vendors calling out prices)
 */
console.log('USE CASE 2: Ambient Scene Generation');
console.log('-'.repeat(70));
console.log('Requirement: Image-to-video with ambient/environmental audio');
console.log('Example: Marketplace with background sounds, conversations');
console.log();

const useCaseTwo = modalities.filter(m =>
  m.category === 'image-to-video' &&
  m.output.audio === true &&
  m.output.audioType === 'ambient'
);

console.log(`Found ${useCaseTwo.length} matching modality/modalities:\n`);
useCaseTwo.forEach(m => {
  console.log(`  ✓ ${m.name} (${m.id})`);
  console.log(`    Input: ${m.input.primary} + ${m.input.secondary.join(', ')}`);
  console.log(`    Output: ${m.output.primary} with ${m.output.audioType} audio`);
  console.log(`    Audio Characteristics: ${m.characteristics.audioCharacteristics?.join(', ') || 'N/A'}`);
  console.log(`    Audio Generation: ${m.characteristics.audioGeneration}`);
  console.log(`    Maturity: ${m.metadata.maturityLevel}`);
  console.log(`    Use Cases: ${m.metadata.commonUseCases.join(', ')}`);
  console.log();
});

console.log('Validation: ' + (useCaseTwo.length > 0 ? '✓ PASSED' : '✗ FAILED'));
console.log();
console.log('='.repeat(70));
console.log();

/**
 * Additional Analysis: Taxonomy Coverage
 */
console.log('TAXONOMY COVERAGE ANALYSIS');
console.log('-'.repeat(70));
console.log();

// Count by category
const categoryCount = {};
modalities.forEach(m => {
  categoryCount[m.category] = (categoryCount[m.category] || 0) + 1;
});

console.log('Modalities by Category:');
Object.entries(categoryCount)
  .sort((a, b) => b[1] - a[1])
  .forEach(([category, count]) => {
    console.log(`  ${category}: ${count}`);
  });

console.log();

// Count by maturity level
const maturityCount = {};
modalities.forEach(m => {
  const level = m.metadata.maturityLevel;
  maturityCount[level] = (maturityCount[level] || 0) + 1;
});

console.log('Modalities by Maturity Level:');
Object.entries(maturityCount)
  .sort((a, b) => b[1] - a[1])
  .forEach(([level, count]) => {
    console.log(`  ${level}: ${count}`);
  });

console.log();

// Audio output analysis
const withAudio = modalities.filter(m => m.output.audio === true);
const withoutAudio = modalities.filter(m => m.output.audio === false);

console.log('Audio Output Analysis:');
console.log(`  With audio: ${withAudio.length}`);
console.log(`  Without audio: ${withoutAudio.length}`);

console.log();

// Summary
console.log('SUMMARY');
console.log('-'.repeat(70));
console.log(`Total Modalities: ${modalities.length}`);
console.log(`Total Categories: ${taxonomy.taxonomy.categories.length}`);
console.log(`Use Case 1 Coverage: ${useCaseOne.length > 0 ? '✓' : '✗'}`);
console.log(`Use Case 2 Coverage: ${useCaseTwo.length > 0 ? '✓' : '✗'}`);
console.log();

if (useCaseOne.length > 0 && useCaseTwo.length > 0) {
  console.log('✓ All core use cases are successfully covered by the taxonomy!');
} else {
  console.log('✗ Some use cases are not covered. Taxonomy needs extension.');
}

console.log();
console.log('='.repeat(70));
