import fs from "fs";

import {
    toGole,
    golePairs,
    goleCount,
    fromGole
} from "@gole-number-system/gole-core";

const testVectors = JSON.parse(
    fs.readFileSync(
        new URL("./test_vectors.json", import.meta.url),
        "utf8"
    )
);

let passed = 0;

for (const test of testVectors) {

    const actualGole = toGole(test.tracking_id);
    const actualPairs = golePairs(test.tracking_id);
    const actualCount = goleCount(test.tracking_id);

    if (actualGole !== test.padded_digits) {
        throw new Error(
            `toGole failed for ${test.tracking_id}`
        );
    }

    if (
        JSON.stringify(actualPairs) !==
        JSON.stringify(test.gole_pairs)
    ) {
        throw new Error(
            `golePairs failed for ${test.tracking_id}`
        );
    }

    if (actualCount !== test.gole_symbol_count) {
        throw new Error(
            `goleCount failed for ${test.tracking_id}`
        );
    }

    passed++;

    console.log(`PASS: ${test.tracking_id}`);
}

// Test reverse conversion using a safe-length example.
const original = "1234567890";
const converted = toGole(original);
const reversed = fromGole(converted);

if (String(reversed) !== original) {
    throw new Error("fromGole validation failed");
}

console.log("\nfromGole validation: PASS");

console.log(
    `\nAll ${passed} test vectors passed successfully!`
);