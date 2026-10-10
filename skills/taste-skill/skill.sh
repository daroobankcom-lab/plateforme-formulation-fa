#!/usr/bin/env bash
# Registre local des skills taste-skill, adapté au dossier `skills/taste-skill/` de ce dépôt.
# (Le registre amont, dans `_meta/skill.sh`, suppose la racine du dépôt d'origine.)
#
# Usage : source ./skills/taste-skill/skill.sh <nom-du-skill>

declare -A SKILLS=(
  [taste-skill]="skills/taste-skill/taste-skill/SKILL.md"
  [taste-skill-v1]="skills/taste-skill/taste-skill-v1/SKILL.md"
  [gpt-taste]="skills/taste-skill/gpt-tasteskill/SKILL.md"
  [image-to-code-skill]="skills/taste-skill/image-to-code-skill/SKILL.md"
  [imagegen-frontend-web]="skills/taste-skill/imagegen-frontend-web/SKILL.md"
  [imagegen-frontend-mobile]="skills/taste-skill/imagegen-frontend-mobile/SKILL.md"
  [brandkit]="skills/taste-skill/brandkit/SKILL.md"
  [redesign-skill]="skills/taste-skill/redesign-skill/SKILL.md"
  [soft-skill]="skills/taste-skill/soft-skill/SKILL.md"
  [output-skill]="skills/taste-skill/output-skill/SKILL.md"
  [minimalist-skill]="skills/taste-skill/minimalist-skill/SKILL.md"
  [brutalist-skill]="skills/taste-skill/brutalist-skill/SKILL.md"
  [stitch-skill]="skills/taste-skill/stitch-skill/SKILL.md"
)

if [[ $# -eq 0 ]]; then
  echo "Usage : source ./skills/taste-skill/skill.sh <nom-du-skill>"
  echo "Skills disponibles : ${!SKILLS[*]}"
else
  echo "${SKILLS[$1]}"
fi