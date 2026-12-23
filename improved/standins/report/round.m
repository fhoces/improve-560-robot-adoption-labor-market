function y = round(x, n)
% Stand-in used only for Table 4: Matlab's round takes a number of decimals, Octave's does not.
  if nargin < 2, y = builtin('round', x); else, y = builtin('round', x * 10^n) / 10^n; end
end
