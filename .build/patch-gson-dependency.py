#!/usr/bin/env python3
"""Patch runtime libraries required by the bundled, relocated PacketEvents."""
from pathlib import Path
import re
import sys

pom = Path("AntiCheat-4.0.0/pom.xml")
if not pom.is_file():
    sys.exit(f"ERROR: Maven POM not found: {pom}")

text = pom.read_text(encoding="utf-8")

# These relocations already exist in the source POM. Dependencies must be
# present before Shade can relocate and package their classes.
expected_relocations = (
    ("<pattern>com.google.gson</pattern>",
     "<shadedPattern>ru.essde.anticheat.libs.gson</shadedPattern>"),
    ("<pattern>net.kyori</pattern>",
     "<shadedPattern>ru.essde.anticheat.libs.kyori</shadedPattern>"),
)
for pattern, shaded in expected_relocations:
    if pattern not in text or shaded not in text:
        sys.exit(f"ERROR: Expected Shade relocation is missing: {pattern}")

dependency_marker = "    <dependencies>\n"
if text.count(dependency_marker) != 1:
    sys.exit("ERROR: Could not identify the dependencies section safely.")

def upsert_dependency(group: str, artifact: str, version: str) -> None:
    global text
    dependency = (
        "        <dependency>\n"
        f"            <groupId>{group}</groupId>\n"
        f"            <artifactId>{artifact}</artifactId>\n"
        f"            <version>{version}</version>\n"
        "        </dependency>"
    )
    pattern = re.compile(
        r"<dependency>\\s*"
        + rf"<groupId>{re.escape(group)}</groupId>\\s*"
        + rf"<artifactId>{re.escape(artifact)}</artifactId>.*?"
        + r"</dependency>",
        re.DOTALL,
    )
    if pattern.search(text):
        text = pattern.sub(lambda _: dependency, text, count=1)
    else:
        text = text.replace(dependency_marker, dependency_marker + dependency + "\n", 1)

upsert_dependency("com.google.code.gson", "gson", "2.15.0")
# ObjectContents is provided by Adventure API 4.25.0+.
upsert_dependency("net.kyori", "adventure-api", "4.25.0")

pom.write_text(text, encoding="utf-8")
print("Gson 2.15.0 and Adventure API 4.25.0 runtime dependencies are present.")
print("Shade relocations target ru.essde.anticheat.libs.gson and ru.essde.anticheat.libs.kyori.")
