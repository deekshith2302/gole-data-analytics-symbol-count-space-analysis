import {
    toGole,
    golePairs,
    goleCount
} from "@gole-number-system/gole-core";

const testIDs = [
    "1234567890",
    "12345",
    "000108698922",
    "068802241878109269",
    "123456789012345678901"
];

const results = testIDs.map(id => ({
    tracking_id: id,
    padded_digits: toGole(id),
    gole_pairs: golePairs(id),
    gole_symbol_count: goleCount(id)
}));

console.table(results);

// Save results as JSON
import fs from "node:fs";

fs.writeFileSync(
    new URL("./test_vectors.json", import.meta.url),
    JSON.stringify(results, null, 4)
);

console.log("Validation test vectors generated!");