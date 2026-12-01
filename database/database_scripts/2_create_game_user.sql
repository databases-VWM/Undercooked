/* Create the game's user */

USE undercooked;

DROP USER IF EXISTS 'game'@'%';

CREATE USER 'game'@'%'  IDENTIFIED BY 'pancake_sandwich';

GRANT SELECT, INSERT, DELETE, EXECUTE, UPDATE ON undercooked.* TO 'game'@'%';

FLUSH PRIVILEGES;