#!/usr/bin/env python3
"""Apply the missing Gson dependency required by the existing Shade relocation."""
from pathlib import Path
import sys

pom = Path("AntiCheat-4.0.0/pom.xml")
if not pom.is_file():
    sys.exit(f"ERROR: Maven POM not found: {pom}")

text = pom.read_text(encoding="utf-8")
if "<pattern>com.google.gson</pattern>" not in text or "<shadedPattern>ru.essde.anticheat.libs.gson</shadedPattern>" not in text:
    sys.exit("ERROR: Expected Gson relocation is missing; refusing to patch an unexpected POM.")

dependency_marker = "    <dependencies>\n"
dependency = """        <dependency>
            <groupId>com.google.code.gson</groupId>
            <artifactId>gson</artifactId>
            <version>2.15.0</version>
        </dependency>
"""
if "<groupId>com.google.code.gson</groupId>" not in text:
    if text.count(dependency_marker) != 1:
        sys.exit("ERROR: Could not identify the dependencies section safely.")
    text = text.replace(dependency_marker, dependency_marker + dependency, 1)
    pom.write_text(text, encoding="utf-8")

print("Gson runtime dependency is present; Shade relocation targets ru.essde.anticheat.libs.gson.")
