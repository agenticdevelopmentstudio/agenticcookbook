---
id: 00000000-0000-0000-0000-000000000002
title: "Getting Started"
type: reference
version: 1.1.0
status: draft
language: en
created: 2026-03-27
modified: 2026-12-31
author: Mike Fullerton
copyright: 2026 Mike Fullerton
license: MIT
summary: "How to set up and start using the Agentic Developer Cookbook in your projects."
platforms: []
tags:
  - quickstart
  - setup
depends-on: []
related: []
references: []
---

# Getting Started

How to install the cookbook, use it while you build, and where to go to work on it.

## Install

Follow the README's [Quick Start](../../README.md#quick-start). In short: run adtoolkit's `./install` for the commands, then `cookbook install` for the cookbook. `cookbook status` exits 0 when everything it installed is in place.

## Use it while you build

`cookbook install` compiles the cookbook into skills and registers them with `skill-router`, which makes them available in every project. They are not listed among your agent's own skills. The agent finds them by route, one level at a time, and reads only the ones that fit the work:

```bash
skill-router route coding --host claude                      # the routes under coding
skill-router route coding/when/writing-tests --host claude   # what applies when writing tests
```

The routes under `coding/when/` are the activities in the [trigger guide](trigger-guide.md). To read a few things yourself first, start with the [top 10 guidelines](top-10-guidelines.md).

## Give your project its own cookbook

A project can keep a cookbook of its own, holding its recipes and settings, in a `cookbook/` folder with a `cookbook.json`. `cookbook-project --help` lists the commands that work on one, and the README's [Cookbooks](../../README.md#cookbooks) section describes the manifest.

## Work on this cookbook

Read the [conventions](conventions.md) for the format every artifact follows and the [glossary](glossary.md) for the terms. The README's [Working on the Cookbook](../../README.md#working-on-the-cookbook) names the authoring skills.

## Change History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.1.0 | 2026-12-31 | Mike Fullerton | Write the guide: install, use, own project, working on the cookbook |
| 1.0.0 | 2026-03-27 | Mike Fullerton | Initial creation |
