function t = table(varargin)
% Stand-in for Matlab's table(), only for the call in the author's output.m (incidenceTable):
%   table(col1, col2, 'RowNames', names, 'VariableNames', {n1 n2})
% Returns a struct that standins/table2latex.m can write. Any other option stops with an error.
  k = find(cellfun(@ischar, varargin), 1);
  t.columns = varargin(1:k-1);
  for i = k:2:nargin
    switch varargin{i}
      case 'RowNames',      t.RowNames = varargin{i+1};
      case 'VariableNames', t.VariableNames = varargin{i+1};
      otherwise, error('table stand-in: option %s is not supported', varargin{i});
    end
  end
end
