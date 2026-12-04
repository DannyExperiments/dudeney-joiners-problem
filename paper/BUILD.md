# Build the paper

From the root of this repository, run the following with Tectonic 0.17.0 and a populated local TeX cache.

~~~sh
review_dir=$(mktemp -d)
(cd paper && SOURCE_DATE_EPOCH=1796342400 tectonic \
  --only-cached --untrusted --keep-logs --outdir "$review_dir" manuscript.tex)
pdfinfo "$review_dir/manuscript.pdf"
~~~

The TeX file and bibliography are the complete manuscript source. The checksum ledger identifies the exact PDF bytes. The supplied PDF was compiled locally offline. The GitHub workflow checks the committed PDF and source artifact hashes.
