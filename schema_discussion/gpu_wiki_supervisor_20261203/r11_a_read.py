"""只读 R11 的问题与具体源行；标准输出 TSV；可选翻页。"""
import argparse,sys,csv
from r09_b_common import rows
V={'operator':('r11_a_operators.tsv','operator root original_device_strength execution_contract reference_line acceptance primary_measurement profile_join_or_original'),
   'history':('r11_a_history.tsv','history_id original_target problem_or_heading selfwritten_reading original_path original_lines disposition'),
   'cccl':('r11_a_cccl.tsv','family contract overloads compile_tests overload_table_rows test_table_rows manual source'),
   'overload':('r03_b_cccl_ptx.tsv.gz','wrapper_symbol typed_arguments ptx_spelling doc_isa_code doc_target_tokens header_path wrapper_definition_lines'),
   'ath':('r11_a_ath_lookup.tsv.gz','native_atom kind bounded_technical_values_or_case method_window source R10_factual_rows original_anchor'),
   'source':('r11_a_source_facts.tsv.gz','id stack kind technical_subject reading_rule fixed_repo path line_intervals'),
   'extra':('r11_a_remaining_facts.tsv.gz','repo path original_line actor kind operand usable_statement'),
   'doc':('r11_a_project_docs.tsv','repo path technical_reading source_api_with_lines version_with_lines'),
   'target':('r11_a_targets.tsv.gz','repo path line original_key source_role condition_or_scope'),
   'build':('r11_a_build_matrix.tsv','form toolkit PTX_ISA operands_or_condition targets_with_cubin rejected_targets first_selected_site_by_target source_records'),
   'kernel':('r11_a_real_kernels.tsv','original_report board kernel join_level same_entry_PTX opcode_static_count_first_PC line_links')}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('view',choices=V);p.add_argument('keyword');p.add_argument('--skip',type=int,default=0);p.add_argument('--limit',type=int,default=15);p.add_argument('--count',action='store_true');a=p.parse_args()
 if a.skip<0 or a.limit<1:p.error('require skip >= 0 and limit >= 1')
 t,cols=V[a.view];cols=cols.split();n=0;w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
 if not a.count:w.writerow(['source_table_row',*cols])
 for i,r in rows(t):
  if a.keyword.lower() not in ' '.join(r[k] for k in cols).lower():continue
  n+=1
  if a.count or n<=a.skip:continue
  w.writerow([t+':'+str(i),*[r[k] for k in cols]])
  if n>=a.skip+a.limit:break
 if a.count:print(n)
if __name__=='__main__':main()
