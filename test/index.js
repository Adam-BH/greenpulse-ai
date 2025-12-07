const fs = require('fs');
const path = require('path');

// Get all .test.js files in the test directory
const testDir = __dirname;
const testFiles = fs.readdirSync(testDir).filter(file => file.endsWith('.test.js'));

console.log(`Found ${testFiles.length} test file(s):\n`);

// Run each test file
testFiles.forEach((file) => {
  console.log(`\n${'='.repeat(50)}`);
  console.log(`Running: ${file}`);
  console.log('='.repeat(50));
  require(path.join(testDir, file));
});

console.log(`\n${'='.repeat(50)}`);
console.log('All tests completed');
console.log('='.repeat(50));
