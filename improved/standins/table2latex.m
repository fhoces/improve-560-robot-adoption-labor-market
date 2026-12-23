function table2latex(t, filename)
% Stand-in for table2latex, which the author's out_tax.m calls and the repository does not hold.
% Writes the table in the layout of the stored file geq_TaxTemp_TaxPerm_incidenceTab.tex.
  f = fopen([filename '.tex'], 'w');
  fprintf(f, '\\begin{tabular}{%s}\n', repmat('l', 1, numel(t.columns) + 1));
  fprintf(f, '%s \\\\ \n\\hline \n', [sprintf('& %s ', t.VariableNames{:})](1:end-1));
  for r = 1:numel(t.RowNames)
    fprintf(f, '%s', t.RowNames{r});
    fprintf(f, ' & %s', cellfun(@(c) num2str(c(r)), t.columns, 'UniformOutput', false){:});
    fprintf(f, ' \\\\ \n');
  end
  fprintf(f, '\\hline \n\\end{tabular}');
  fclose(f);
end
