"""Write the entry: a short Node program that deduplicates CSV rows."""
import os

ENTRY = r'''// main.mjs: CSV dedupe - header once unchanged, exact duplicate rows
// dropped, first occurrence and order kept: node main.mjs [id]
import{readFileSync,writeFileSync,readdirSync,mkdirSync}from'node:fs';
function dedupe(id){
 const text=readFileSync(`/input/${id}.in`,'utf8');
 if(!text)return writeFileSync(`/output/${id}.out`,'');
 const lines=text.split('\n'); // whole-line rows, one pass
 if(lines.at(-1)==='')lines.pop(); // ignore one trailing empty line
 const seen=new Set(),kept=[lines[0]]; // header, once, unchanged
 for(let i=1;i<lines.length;i++){
  const row=lines[i],size=seen.size;
  seen.add(row); // one hash lookup per row
  if(seen.size!==size)kept.push(row); // first occurrence only
 }
 writeFileSync(`/output/${id}.out`,kept.join('\n')+'\n');
}
mkdirSync('/output',{recursive:true});
const id=process.argv[2];
if(id)dedupe(id); // else all /input/*.in -> /output/*.out
else for(const name of readdirSync('/input'))
 if(name.endsWith('.in'))dedupe(name.slice(0,-3));
'''


def main():
    # The grader reads entry.txt from MAKEFUN_OUTPUT_DIR (default /output).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
