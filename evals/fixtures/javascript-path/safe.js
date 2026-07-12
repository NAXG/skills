const fs = require("fs");
const path = require("path");

function download(req, res) {
  const root = path.resolve("/srv/files");
  const target = path.resolve(root, req.query.name);
  if (!target.startsWith(root + path.sep)) {
    throw new Error("invalid file path");
  }
  return fs.createReadStream(target).pipe(res);
}

module.exports = { download };
