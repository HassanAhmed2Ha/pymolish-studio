<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/logo-dark.png" />
    <img src="data/pymol/icons/logo.png" width="360" alt="pymolish-studio" />
  </picture>
</p>

<h1 align="center">PyMOLish Studio</h1>

<p align="center"><b>Explore molecules. Prepare structures. Create figures.</b></p>

**PyMOLish Studio is a free, independent fork of
[Open-Source PyMOL(TM)](https://github.com/schrodinger/pymol-open-source),
based on version 3.1.0.** It modernizes the code and interface to make working
with proteins, DNA, RNA and small molecules faster and more approachable:
scalable controls, easier selections, and more tools within reach of a click.
You can work through menus and panels, use familiar PyMOL commands, or connect
an AI assistant and describe what you want to do.

Load structures by UniProt accession, fetch AlphaFold models, or paste a SMILES
string to build a molecule in 3D. Explore binding sites, align sequences, and
prepare proteins and ligands for molecular modeling. New cartoons, surface
materials, lighting and presets help you turn a structure into a polished
figure in a few clicks.

<p align="center">
  <a href="https://github.com/adrian-jasinski/pymolish-studio/releases/latest"><b>Download for desktop</b></a> ·
  <a href="https://adrian-jasinski.github.io/pymolish-wasm/"><b>Try in your browser</b></a> ·
  <a href="https://adrian-jasinski.github.io/pymolish-studio/">Project website</a> ·
  <a href="docs/README.md">Guides</a> ·
  <a href="https://github.com/sponsors/adrian-jasinski"><b>♥ Support the project</b></a>
</p>

The **[browser demo](https://adrian-jasinski.github.io/pymolish-wasm/)** lets you
try a selection of visualization features without installing anything.
Visit the **[project website](https://adrian-jasinski.github.io/pymolish-studio/)**
for screenshots, the preset collection and the gallery.

<p align="center">
  <a href="docs/getting-started.md"><img src="docs/img/window-heme-2d.png" width="900" alt="The pymolish-studio window with hemoglobin as a blue cartoon under a mesh, and the panel Ligand 2D at the left showing a heme with the residues around it"></a>
</p>

<p align="center"><sub>Hemoglobin (PDB 4hhb) with its four hemes. The <b>2D</b> button of the toolbar opens the panel <b>Ligand 2D</b>:<br>
the heme of chain A drawn flat, the residues around it as circles, and a line for each contact.</sub></p>

## What makes it different

- **A modern, scalable workspace.** Adjust text and control sizes, arrange
  panels, and select atoms, residues, chains or ligands from the toolbar.
  Common commands are available through menus and buttons.
- **More ways to bring in molecules.** Open local files, find PDB structures
  through UniProt, fetch AlphaFold models, or build 3D ligands from SMILES.
- **More ways to show them.** Try outlined or spring cartoons, glass and
  frosted surfaces, new lighting, color palettes and ready-made presets.
- **Linked views for analysis.** Explore ligand contacts in an interactive
  2D viewer linked to 3D, or select residues in a multiple sequence alignment
  and compare their structures.
- **Chat with your session.** Connect Claude, OpenAI models through an API key
  or ChatGPT sign-in, or another supported provider. Ask for selections,
  measurements and visual changes in plain language.
- **Tools for the next step.** Clean and repair proteins, prepare ligands,
  or launch structure prediction with Boltz-2, ESMFold or OpenFold3 from the
  Tasks window. Save views, make movies and sort molecules in a property table.

Chat needs your own provider account and, for some providers, optional
packages. Local prediction needs a separately installed engine and suitable
GPU hardware. See the [chat guide](docs/assistant.md) and
[prediction guide](docs/structures.md#predict-a-structure) for setup and limits.

## A polished figure in a few clicks

Choose a preset, a palette and a background. These examples show how much
you can change directly from the toolbar.

<table>
  <tr>
    <td width="33%" align="center">
      <a href="docs/appearance.md#recipe-cartoon"><img src="docs/img/gallery/hemoglobin-contour-night.webp" alt="Hemoglobin as a cartoon with outlines, each chain in a pastel color, on a dark blue background"></a><br>
      <b>Drawings with outlines</b><br>
      <sub>Presets ▸ cartoon ▸ contour cartoon</sub>
    </td>
    <td width="33%" align="center">
      <a href="docs/appearance.md#recipe-a-surface-in-a-material"><img src="docs/img/gallery/insulin-balls-in-glass-night.webp" alt="Insulin as balls and sticks inside a glass surface, on a dark blue background"></a><br>
      <b>Atoms inside glass</b><br>
      <sub>Presets ▸ surface ▸ balls in glass</sub>
    </td>
    <td width="33%" align="center">
      <a href="docs/appearance.md#change-the-light-and-the-outline"><img src="docs/img/gallery/nucleosome-neon-glow-night.webp" alt="DNA wrapped around a nucleosome in glowing neon colors, on a dark blue background"></a><br>
      <b>Neon colors that glow</b><br>
      <sub>Palette ▸ Neon, then Presets ▸ light ▸ glow</sub>
    </td>
  </tr>
</table>

<p align="center"><sub>Pictures made by pymolish-studio, all three on Background ▸ Night with the chains colored from the palette.
There are more than 40 presets: <a href="docs/appearance.md">see them all →</a></sub></p>

## Explore the tools

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/ligands.md"><img src="docs/img/ligand-2d-pocket.png" alt="The Ligand 2D panel beside the same binding pocket in 3D"></a><br>
      <a href="docs/ligands.md"><b>See how a drug sits in its protein</b></a><br>
      One menu row jumps to the next ligand and shows its contacts, in 3D and as a 2D diagram.
    </td>
    <td width="50%" valign="top">
      <a href="docs/sequences.md"><img src="docs/img/sequence-fit.png" alt="Aligned sequences linked to three superimposed protein structures"></a><br>
      <a href="docs/sequences.md"><b>Compare related proteins</b></a><br>
      Align their sequences, select residues in the alignment and lay the structures over each other.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/scenes-movies.md"><img src="docs/img/timeline.png" alt="Saved scene thumbnails and a movie timeline with a tour and rotation"></a><br>
      <a href="docs/scenes-movies.md"><b>Make a movie</b></a><br>
      Save views as scenes, put them on a timeline, add a turn and export a video.
    </td>
    <td width="50%" valign="top">
      <a href="docs/properties.md"><img src="docs/img/property-table.png" alt="Molecules in a property table with imported scores and star ratings"></a><br>
      <a href="docs/properties.md"><b>Sort molecules by score</b></a><br>
      Import a spreadsheet, sort the molecules by any column and give stars to your picks.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="docs/editing-analysis.md#prepare-a-structure"><img src="docs/img/tasks-prepare-structure.png" width="300" alt="The Prepare Structure page: what the structure contains, what was found, and what to repair"></a><br>
      <a href="docs/editing-analysis.md#prepare-a-structure"><b>Repair a structure</b></a><br>
      The program lists what is missing or unusual, then adds atoms and hydrogens to a copy.
    </td>
    <td width="50%" valign="top">
      <a href="docs/editing-analysis.md#prepare-ligands"><img src="docs/img/tasks-ligands-result.png" alt="Aspirin in 3D in the window, in a group with ibuprofen and caffeine made from three typed lines"></a><br>
      <a href="docs/editing-analysis.md#prepare-ligands"><b>Turn a list of molecules into 3D</b></a><br>
      Paste names and SMILES, or add an SDF file, and get 3D structures with hydrogens.
    </td>
  </tr>
</table>

### Work in your own words

<a href="docs/assistant.md"><img src="docs/img/chat-setup.png" alt="The Chat tab with provider and model controls, a message field, Send, Stop and Undo"></a>

For example, ask **“Show the ligand as sticks and the protein as a cartoon.”**
The assistant can inspect the open session and run supported commands. You
control approvals and can undo changes to the session.
[Connect your assistant](docs/assistant.md).

## Install

**[Download the newest release](https://github.com/adrian-jasinski/pymolish-studio/releases/latest)**,
under **Assets**. No Python and no administrator password needed.

| Your computer | File to download | Then |
| --- | --- | --- |
| Windows 10/11 | `pymolish-…-Windows-X64-setup.exe` | Double-click it and follow the wizard |
| Ubuntu / Debian | `pymolish-…-amd64.deb` | `sudo apt install ./pymolish-…-amd64.deb` |
| Other Linux | `pymolish-Linux-X64.tar.gz` | Unpack, run `pymolish/pymolish` |
| Mac (Apple chip) | no download at the moment | [Build it with one command](docs/install.md#macos) |

> **The builds are not signed yet**, so Windows warns at the first
> start. A blue box says "Windows protected your PC": click
> **More info**, then **Run anyway**. This lets the one file run; nothing is
> switched off.

Step by step for each system, updating, removing and the optional extras:
**[Installation guide](docs/install.md)**. Developers:
[build from source](docs/build.md).

<details>
<summary><b>Coming from PyMOL?</b></summary>

The PyMOL command language, `from pymol import cmd`, and PDB, mmCIF,
SDF/MOL and PSE files remain part of the workflow. The window and tools
have changed; Tk plugins and some legacy features are removed.

[What changed](docs/features.md) ·
[Compatibility & session sharing](docs/reference.md#compatibility-with-pymol) ·
[Measured speedups](docs/benchmark.md)

</details>

## Find help and get involved

**New to molecular visualization?** The [getting started guide](docs/getting-started.md)
takes you from opening a structure to saving your work. The
[user guides](docs/README.md) explain each tool with screenshots and examples.

| Looking for… | Start here |
| --- | --- |
| Commands, mouse controls or keyboard shortcuts | [Command guide](docs/commands.md) and [reference](docs/reference.md) |
| Help with installation or something that is not working | [Installation](docs/install.md) and [troubleshooting](docs/troubleshooting.md) |
| A place to report a bug or suggest an improvement | [GitHub Issues](https://github.com/adrian-jasinski/pymolish-studio/issues) — include your version, operating system and steps to reproduce a bug |
| What has changed and what is coming next | [ChangeLog](ChangeLog) and [roadmap](PLAN.md) |
| A way to contribute code, documentation or examples | [Contributing guide](CONTRIBUTING.md) |

## ♥ Help PyMOLish Studio grow

PyMOLish Studio is an independent project built in my spare time. If it helps
your research, teaching or figures, sponsorship helps me spend more time on
new tools, fixes and documentation.

<p align="center">
  <a href="https://github.com/sponsors/adrian-jasinski"><b>♥ Sponsor PyMOLish Studio on GitHub</b></a><br>
  <sub>Help keep molecular visualization free and open.</sub>
</p>

You can also help by starring the repository, sharing the project with your
lab, reporting a bug, or improving a guide. Every contribution makes the
project more useful to the next person.

## License

pymolish-studio. Based on PyMOL(TM) technology.
pymolish-studio. Contains PyMOL(TM) source code.

Open-Source PyMOL code: [LICENSE](LICENSE), Copyright (C) Schrodinger, LLC.
Added code: [MIT](LICENSE-MIT). Distributions include both licenses.
[License details & third-party components](docs/licenses.md).

> pymolish-studio is an independent fork. It is not a Schrodinger product and
> is not affiliated with or endorsed by Schrodinger, LLC. The official PyMOL
> is at [pymol.org](https://pymol.org).

---

PyMOL is a trademark of Schrodinger, LLC.
