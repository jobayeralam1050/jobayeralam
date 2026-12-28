import yaml from "js-yaml";
export default function (cfg) {
  cfg.addDataExtension("yaml", (s) => yaml.load(s));
  cfg.addShortcode("year", () => String(new Date().getFullYear()));
  cfg.addPassthroughCopy("src/assets");
  cfg.addPassthroughCopy({ "src/static": "/" });
  cfg.addWatchTarget("src/assets");
  cfg.addCollection("posts", (c) => c.getFilteredByGlob("src/blog/posts/*.md").reverse());
  cfg.addFilter("by", (list, category) => (list || []).filter((x) => x.category === category));
  cfg.addFilter("nice", (d) => new Date(d).toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }));
  cfg.addFilter("iso", (d) => new Date(d).toISOString().slice(0, 10));
  return { dir: { input: "src", output: "_site" }, pathPrefix: process.env.PATH_PREFIX || "/", markdownTemplateEngine: false };
}
