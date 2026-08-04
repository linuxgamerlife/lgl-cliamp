repo_root := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)

.PHONY: srpm
srpm:
	$(repo_root)/lgl/build-srpm.sh "$(outdir)"
