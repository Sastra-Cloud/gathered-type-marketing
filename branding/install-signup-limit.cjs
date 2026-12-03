const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const root = process.argv[2];
assert.equal(require(path.join(root, 'package.json')).version, '6.73.0');
const dir = path.join(root, 'core/server/services/members/members-api/controllers');
const file = path.join(dir, 'router-controller.js');
const source = fs.readFileSync(file, 'utf8');
// Match the signup handoff after validation of requested newsletters. A changed
// upstream controller must be reviewed before another image can be built.
const anchor = '    return await this._sendEmailWithMagicLink({\n      email: normalizedEmail,\n      tokenData,\n      requestedType: emailType,\n      referrer,\n    });';
assert.equal(source.split(anchor).length, 2, 'Review Ghost signup controller before building');
const guard = `    const reserveSignup = require('./signup-limit.cjs');
    const db = require('../../../../data/db');
    if (!(await reserveSignup(db.knex, normalizedEmail))) {
      throw new errors.TooManyRequestsError({ message: 'Please wait before requesting another confirmation email.' });
    }

`;
fs.copyFileSync(path.join(__dirname, 'signup-limit.cjs'), path.join(dir, 'signup-limit.cjs'));
fs.writeFileSync(file, source.replace(anchor, guard + anchor));
