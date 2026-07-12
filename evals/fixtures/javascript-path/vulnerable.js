const fs = require("fs");
const path = require("path");

function download(req, res) {
  const target = path.join("/srv/files", req.query.name);
  return fs.createReadStream(target).pipe(res);
}

module.exports = { download };
