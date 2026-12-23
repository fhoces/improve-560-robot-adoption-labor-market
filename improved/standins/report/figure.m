function f = figure(varargin)
% Stand-in used only when the author's out_robot.m and out_tax.m run. They write fig.PaperUnits = ..., which needs a Matlab
% figure object. In Octave a figure is a plain number and this stops with an error. So: a struct that carries the name.
% No figure is drawn or saved. No number the scripts print depends on a figure.
  if nargin == 0        % Octave's gcf asks for a new figure: give it an invisible one
    f = __go_figure__(NaN, 'visible', 'off'); set(0, 'currentfigure', f);
  elseif isstruct(varargin{1}), f = varargin{1};
  else, f = struct(varargin{:}); f.name = f.Name;
  end
end
