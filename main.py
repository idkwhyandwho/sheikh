import logging
import scraper
import data_processor
import os

# Configure logging for the entire application
# Log to both a file and the console
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler("scraping.log"), logging.StreamHandler()])

def main():
    """Main function to run the web scraping and data processing pipeline."""
    logging.info("--- Starting Web Scraping and Processing Pipeline ---")

    output_dir = "output"

    try:
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        logging.info(f"Output directory '{output_dir}' is ready.")

        # 1. Scrape the data
        logging.info("Step 1: Scraping data from books.toscrape.com")
        raw_data = scraper.scrape_all_books()

        if not raw_data:
            logging.error("Scraping did not return any data. Exiting.")
            return

        logging.info(f"Successfully scraped {len(raw_data)} books.")

        # 2. Clean and process the data
        logging.info("Step 2: Cleaning and processing the data.")
        cleaned_df = data_processor.clean_data(raw_data)

        if cleaned_df.empty:
            logging.error("Data cleaning resulted in an empty DataFrame. Exiting.")
            return

        logging.info("Data cleaned successfully. Sample:")
        # Using logging to print the head, to keep output consistent
        logging.info("\n" + cleaned_df.head().to_string())


        # 3. Export the data to files
        logging.info("Step 3: Exporting data to files.")
        data_processor.export_to_json(cleaned_df, os.path.join(output_dir, "books.json"))
        data_processor.export_to_csv(cleaned_df, os.path.join(output_dir, "books.csv"))
        data_processor.export_to_excel(cleaned_df, os.path.join(output_dir, "books.xlsx"))
        logging.info(f"All data exported successfully to the '{output_dir}' directory.")

    except Exception as e:
        logging.critical(f"An unexpected error occurred in the main pipeline: {e}", exc_info=True)
    finally:
        logging.info("--- Pipeline Finished ---")

if __name__ == '__main__':
    main()
