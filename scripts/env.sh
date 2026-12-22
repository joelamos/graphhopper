# JDK 25 is preinstalled on the runners, but isn't the default
if [ -n "${GITHUB_ACTIONS:-}" ]; then
  JAVA_HOME=$(printenv | sed -n 's/^JAVA_HOME_25_[A-Z0-9]*=//p' | head -1)
  export JAVA_HOME PATH="$JAVA_HOME/bin:$PATH"
  java -version
fi
set -a
source versions.env
set +a
