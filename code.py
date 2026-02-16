// Function to determine the count of animals with four legs
function countAnimalsWithFourLegs(animals) {
  // Define the leg counts for each type of animal
  const legCounts = {
    'lion': 4,
    'deer': 4,
    'elephant': 4,
    'horse': 4,
    'dog': 4,
    'cat': 4,
    'monkey': 2,
    'parrot': 2,
    'ostrich': 2,
    'snake': 0,
    'worm': 0,
    'spider': 'multiple',
    'ant': 'multiple',
    'centipede': 'multiple'
  };

  // Initialize the count of animals with four legs
  let countOfFourLegs = 0;

  // Iterate through each animal in the array
  for (const animal of animals) {
    // Get the leg count for the current animal
    const legCount = legCounts[animal.toLowerCase()];

    // Print the leg count for each animal
    console.log(`${animal} has ${legCount} legs.`);

    // Check if the animal has exactly four legs
    if (legCount === 4) {
      countOfFourLegs++;
    }
  }

  // Print the final count of animals with four legs
  console.log(`\nTotal animals with four legs: ${countOfFourLegs}`);

  // Return the count of animals with four legs
  return countOfFourLegs;
}

// Example 1
const animals1 = ['lion', 'monkey', 'deer', 'snake', 'elephant'];
console.log('\nExample 1:');
countAnimalsWithFourLegs(animals1);

// Example 2
const animals2 = ['frog', 'horse', 'spider', 'ant'];
console.log('\nExample 2:');
countAnimalsWithFourLegs(animals2);
