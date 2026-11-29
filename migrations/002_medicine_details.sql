BEGIN;

ALTER TABLE medicine ADD COLUMN generic_name VARCHAR(120) NOT NULL DEFAULT '';
ALTER TABLE medicine ADD COLUMN category VARCHAR(80) NOT NULL DEFAULT '';
ALTER TABLE medicine ADD COLUMN is_sample INTEGER NOT NULL DEFAULT 0 CHECK (is_sample IN (0, 1));

CREATE INDEX IF NOT EXISTS ix_medicine_category ON medicine(category);
CREATE INDEX IF NOT EXISTS ix_medicine_generic_name ON medicine(generic_name);

COMMIT;
