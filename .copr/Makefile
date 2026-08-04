repo_root := $(abspath $(dir $(lastword $(MAKEFILE_LIST)))/..)

.PHONY: srpm
srpm:
	dnf -y install git golang
	$(repo_root)/lgl/build-srpm.sh "$(outdir)"
