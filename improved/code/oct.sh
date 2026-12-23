#!/bin/bash
# Calls GNU Octave. Set OCTAVE to another command if needed.
exec ${OCTAVE:-octave-cli --norc} "$@"
