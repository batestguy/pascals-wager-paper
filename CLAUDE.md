# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A philosophy paper on Pascal's Wager ("PW"), at the draft stage. It is a writing project: there is no code, build, lint or test step, and as of 2026-12-27 it is not a git repository, so edits cannot be undone from history.

`Pascal.txt` is the only source: a short draft titled "The Thousand-Envelope Argument: A Label-Indeterminacy Diagnosis of Pascal's Wager".

## The argument (keep these commitments consistent when editing)

- **Target:** the expectation form of the Wager, not Pascal's pastoral remarks.
- **Core claim:** the infinite payoff comes from a *soteriological label* ("God rewards belief with eternal life"), not from "God exists". The Wager treats that unverified label as if it were an observed payoff.
- **Formal claim:** each religious option `i` has a label `L_i` (payoff schedule), an act `A_i` and a hypothesis `H_i`. With no authoritative label there is a family of incompatible matrices, not one. A label-neutral (permutation-invariant) prior gives no unique maximizer; a non-neutral prior encodes the conclusion.
- **Claimed advance over the many-gods objection:** the problem is the evidential status of the payoff description, not the number of rival gods.
- **Scope limits the draft sets for itself:** the conclusion is conditional (wagering may be rational for someone who already accepts `L_k`), and it does not rest on infinite utility being incoherent.

## State of the draft

- **Final paragraph is a to-do note, not paper text.** It says what remains: formalize the symmetry result, then connect it to the "neutral calculator" diagnosis and the decision-under-ignorance literature. The symmetry result is currently asserted, not proved.
- **There is no bibliography.** Oppy and Neiva are named without works or pages. The "neutral calculator" diagnosis, the "formal but not substantive" reply, the run-off strategy and "genuine options" are used without a source, as is the Pascal quotation "reason can decide nothing here". Check each against the actual text before citing it.
- **The math was damaged by copy-paste.** Each symbol appears twice and is split over several lines with zero-width characters (e.g. `L` / `i` / `L ` / `i` for `L_i`). Read each cluster as one symbol, and expect exact-match edits across those lines to fail.
