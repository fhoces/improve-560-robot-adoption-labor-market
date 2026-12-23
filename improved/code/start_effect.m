% What the average real wage effect would be at the author's starting values, with nothing solved: that start for both runs,
% prices from the author's func.cpi, the author's weights. Shows that the solver, not the starting file, gives the result.
% Usage: octave-cli --norc start_effect.m <copy of the repository>
a = argv(); cd(fullfile(a{end}, 'code')); addpath(genpath(pwd));
env = load('../input/env.mat'); par = load('../input/par.mat'); init = load('../input/init.mat'); figs = load('../input/figs.mat');
T = figs.tEval; none = repmat(init.frm.density(:,:,1), 1, 1, env.nYears);
c1 = func.cpi(env, par, init.wages, init.frm.density); c2 = func.cpi(env, par, init.wages, none);
w = squeeze(sum(sum(sum(init.wrk.density(:,:,:,:,:,T), 3), 2), 1)); s = sum(sum(init.wages(1:3,:,T) .* w));
printf('average real wage effect in 2019 at the starting values, nothing solved: %.4f percent; every group the same\n', 100*log((s/c1(T))/(s/c2(T))));
