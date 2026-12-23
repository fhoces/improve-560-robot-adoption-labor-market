% Runs the author's unchanged solver.m, and out_robot.m and out_tax.m, in place of the author's master.m.
% Usage: octave-cli --norc drive.m <copy of the repository> <experiment: 1, 2, 3> <start: author | far>
%        octave-cli --norc drive.m <copy of the repository> report
% The scripts use the variables env, par, init, exper, sol, figs, filename and sp, as master.m sets them.
drv.a = argv(); drv.here = fileparts(mfilename('fullpath'));
drv.k = find(strcmp(drv.a, 'report')); if isempty(drv.k), drv.k = numel(drv.a) - 1; end
drv.here = make_absolute_filename(drv.here);
addpath(fullfile(drv.here, '..', 'standins'));
save_default_options('-v7'); page_screen_output(false); set(0, 'defaultfigurevisible', 'off');
cd(fullfile(drv.a{drv.k-1}, 'code'));
addpath(genpath(pwd))
env = load('../input/env.mat'); par = load('../input/par.mat'); init = load('../input/init.mat');
exper = load('../input/exper.mat'); sol = load('../input/sol.mat'); figs = load('../input/figs.mat');
filename = '_';
if strcmp(drv.a{drv.k}, 'report')
  addpath(fullfile(drv.here, '..', 'standins', 'report'));   % the author's figures are not drawn, see figure.m there
  sp.exper = 1;
  out_robot
  close all
  out_tax
else
  sp.exper = str2double(drv.a{drv.k});
  if strcmp(drv.a{drv.k+1}, 'far')
    % our second start: 1990 ratios of wages to the wage of "Other (Services)", 1990 distributions of firms and workers
    drv.w = init.wages;
    init.wages(1:3,:,:) = init.wages(1:3,:,1) ./ init.wages(1,2,1) .* init.wages(1,2,:);
    printf('far start: largest log gap to the author''s start %g\n', max(abs(log(init.wages(:) ./ drv.w(:)))));
    init.frm.density = repmat(init.frm.density(:,:,1), 1, 1, env.nYears);
    init.wrk.density = repmat(init.wrk.density(:,:,:,:,:,1), 1, 1, 1, 1, 1, env.nYears);
    sol.iter.ge = 300;   % the limit of rounds, not a tolerance
  end
  printf('tolerances: wages %g, labor supply %g, firms %g; at most %d rounds\n', sol.tol.ge.wages, sol.tol.ge.supplyLabor, sol.tol.ge.densityFrm, sol.iter.ge);
  drv.t = tic;
  solver
  printf('DONE experiment %d, second run: %d rounds, last changes: wages %g, labor supply %g, firms %g; %.0f seconds\n', ...
         sp.exper, iterShooting, errWages, errsupplyLabor, errDensityFrm, toc(drv.t));
end
