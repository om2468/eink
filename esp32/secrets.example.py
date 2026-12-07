# Copy to secrets.py on the board (it's kept out of git). The token lets the
# board start the publish workflow on time, since GitHub's own schedule often
# skips runs. Without it the board still works and relies on that schedule.
#
# Create a fine-grained token at https://github.com/settings/personal-access-tokens
# with access to only the om2468/eink repository and one permission:
# Actions: Read and write.
GITHUB_TOKEN = "github_pat_..."
