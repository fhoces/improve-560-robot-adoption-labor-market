% Usage: octave-cli --norc tests/test_standins.m <repository folder of the author> <scratch folder>
a = argv(); repo = a{end-1}; tmp = a{end};
addpath(fullfile(fileparts(mfilename('fullpath')), '..', 'standins'));
% 1. Euler's constant: harmonic number minus log, with two correction terms
n = 1e6; g = sum(1 ./ (n:-1:1)) - log(n) - 1/(2*n) + 1/(12*n^2);
ok = abs(g - double(eulergamma)) < 1e-12; printf('%s eulergamma, gap %.1e\n', {'FAIL','PASS'}{ok+1}, abs(g - eulergamma));
% 2. the author's stored table, read, rebuilt through both stand-ins, compared as text without trailing blanks
src = strtrim(strsplit(fileread(fullfile(repo, 'output', 'geq_TaxTemp_TaxPerm_incidenceTab.tex')), "\n"));
names = {}; x = [];
for i = 4:11
  p = strsplit(src{i}(1:end-2), '&'); names{end+1,1} = strtrim(p{1}); x(end+1,:) = [str2double(p{2}) str2double(p{3})];
end
t = table(x(:,1), x(:,2), 'RowNames', names, 'VariableNames', {'Temporary Robot Tax' 'Permanent Robot Tax'});
table2latex(t, fullfile(tmp, 'tab'));
got = strtrim(strsplit(fileread(fullfile(tmp, 'tab.tex')), "\n"));
ok = isequal(got, src); printf('%s table and table2latex give the author''s file back\n', {'FAIL','PASS'}{ok+1});
if !ok, disp(src'); disp(got'); end
% 3. round with decimals, and the figure stand-ins, used only when the author's reporting scripts run
addpath(fullfile(fileparts(mfilename('fullpath')), '..', 'standins', 'report'));
ok = isequal([round(-0.875, 2) round(10.304, 2) round(2.5) round(-31.0891, 2)], [-0.88 10.30 3 -31.09]);
printf('%s round with decimals\n', {'FAIL','PASS'}{ok+1});
f = figure('Name', 'abc'); f.PaperSize = [16 12]; l = legend({'x'}); l.FontSize = 15; g = figure(f);
ok = strcmp(get(g, 'name'), 'abc'); printf('%s figure, legend and get take the author''s calls\n', {'FAIL','PASS'}{ok+1});
