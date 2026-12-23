function v = get(h, varargin)
% Stand-in, see figure.m. A struct from figure.m gives its field; everything else goes to Octave's own get.
  if isstruct(h), v = h.(varargin{1}); else, v = builtin('get', h, varargin{:}); end
end
