# Directories that tests walking the repository should skip: Git files, virtual environments, and third-party, build
# and test fixture files. This extends the default of jscc.testing.filesystem.walk().
EXCLUDED = ('.git', '.ve', '.venv', '_static', 'build', 'fixtures', '_build', '_readthedocs')
